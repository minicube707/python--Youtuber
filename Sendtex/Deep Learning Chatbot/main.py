import json
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

MAX_MOTS = 20  # must be the same value as in entrainer.py


# ---------------- Load the vocabulary and the model ----------------
with open("vocab.json", encoding="utf-8") as f:
    vocab = json.load(f)

# Rebuild the same tokenizer as during training
vect = layers.TextVectorization(vocabulary=vocab, output_sequence_length=MAX_MOTS)

# Load the best model saved during training
model = keras.models.load_model("chatbot.keras")

# Numbers of the start and end markers
debut, fin = vocab.index("startseq"), vocab.index("endseq")


# ---------------- Chat loop ----------------
while True:

    question = input("You: ")

    if question == "quit":
        break
    
    if not question.strip():
        continue

    # Turn the question into numbers
    x = vect(np.array([question])).numpy()

    # The answer starts empty (zeros = padding), except for the start marker
    y = np.zeros((1, MAX_MOTS + 1), dtype="int64")
    y[0, 0] = debut
    mots = []

    # Generate the answer one word at a time
    for i in range(MAX_MOTS):
        # Scores of every vocabulary word for position i
        scores = model({"question": x, "reponse": y}, training=False).numpy()[0, i]

        # Forbid padding (0), unknown word (1) and the start marker
        scores[[0, 1, debut]] = -1e9

        # Pick randomly among the 20 best words
        best = np.argsort(scores)[-20:]
        # Temperature: lower = safer answers, higher = more random
        p = np.exp((scores[best] - scores[best].max()) / 0.7).astype("float64")
        suivant = int(np.random.choice(best, p=p / p.sum()))

        # Stop when the model predicts the end of the sentence
        if suivant == fin:
            break

        mots.append(vocab[suivant])
        y[0, i + 1] = suivant  # feed the chosen word back into the decoder

    print("Bot :", " ".join(mots))