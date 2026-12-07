import json
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers


# ---------------- Settings ----------------
# MAX_MOTS : maximum number of words per sentence
# VOCAB    : maximum number of different words the model knows
# DIM      : size of the vector representing each word
# UNITES   : size of the GRU memory
MAX_MOTS, VOCAB, DIM, UNITES = 20, 10000, 128, 256
MAX_PAIRES = 300_000  # maximum number of question/answer pairs used for training


# ---------------- Load the data ----------------
# Line N of train.from is a comment, line N of train.to is its reply
questions, reponses = [], []
with open("train.from", encoding="utf-8") as f, open("train.to", encoding="utf-8") as t:
    for q, r in zip(f, t):

        # Remove the "newlinechar" markers added during data preparation
        q = q.replace("newlinechar", " ").strip()
        r = r.replace("newlinechar", " ").strip()

        # Keep only pairs where both sentences are non-empty and short enough
        if 0 < len(q.split()) <= MAX_MOTS and 0 < len(r.split()) <= MAX_MOTS:
            questions.append(q)

            # Mark where each answer starts and ends
            reponses.append("startseq " + r + " endseq")
        if len(questions) >= MAX_PAIRES:
            break

print(len(questions), "paires")


# ---------------- Tokenization ----------------
# Transform the words into numbers (lowercase, punctuation removed)
# The length is MAX_MOTS + 2 to leave room for startseq and endseq
vect = layers.TextVectorization(max_tokens=VOCAB, output_sequence_length=MAX_MOTS + 2)
vect.adapt(questions + reponses)                        # build the vocabulary
x = vect(np.array(questions)).numpy()[:, :MAX_MOTS]     # encoder input
y = vect(np.array(reponses)).numpy()                    # decoder input and target
taille = len(vect.get_vocabulary())                     # actual vocabulary size


# ---------------- Model ----------------
# Two inputs: the question, and the answer written so far
enc_in = keras.Input(shape=(MAX_MOTS,), name="question")
dec_in = keras.Input(shape=(MAX_MOTS + 1,), name="reponse")

# Shared word embedding; mask_zero=True ignores the padding
embedding = layers.Embedding(taille, DIM, mask_zero=True)

# Encoder: reads the question
# enc_seq = output for every word, etat = final summary of the sentence
enc_seq, etat = layers.GRU(UNITES, return_sequences=True, return_state=True)(embedding(enc_in))

# Decoder: writes the answer, starting from the encoder's summary
dec_seq = layers.GRU(UNITES, return_sequences=True)(embedding(dec_in), initial_state=etat)

# Attention: lets the decoder look back at the important words of the question
contexte = layers.Attention()([dec_seq, enc_seq])

# Dropout randomly disables 30% of the values to reduce overfitting
merged = layers.Concatenate()([dec_seq, contexte])
merged = layers.Dropout(0.3)(merged)
sortie = layers.Dense(taille)(merged)

model = keras.Model([enc_in, dec_in], sortie)
# from_logits=True because the Dense layer has no softmax
model.compile(optimizer="adam",
              loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True))


# ---------------- Training ----------------
# Save the vocabulary: discuter.py needs it
with open("vocab.json", "w", encoding="utf-8") as f:
    json.dump(vect.get_vocabulary(), f)

# Teacher forcing: the decoder receives the answer without its last token
# and must predict the same answer shifted by one word
model.fit({"question": x, "reponse": y[:, :-1]}, y[:, 1:],
          batch_size=64,
          epochs=10,             # number of passes over the data
          validation_split=0.1,  # 10% kept to check the model
          # Keep only the best version (lowest validation loss)
           callbacks=[
              keras.callbacks.ModelCheckpoint("chatbot.keras", save_best_only=True),
              # Stop if val_loss has not improved for 2 epochs
              keras.callbacks.EarlyStopping(monitor='val_loss', patience=2, restore_best_weights=True)])