import nltk
from nltk.corpus import state_union
from nltk.tokenize import PunktSentenceTokenizer

# ========================================
# SPEECH TAGGING
# ========================================
# Speech tagging (Part-of-Speech tagging) is a Natural Language Processing (NLP) technique used to identify
# the grammatical role of each word in a sentence, such as nouns, verbs, adjectives, and adverbs.
# In Python, the NLTK library provides tools like pos_tag() to automatically assign grammatical labels to words.
# Before tagging, PunktSentenceTokenizer can be used to split a text into individual sentences.
# Speech tagging helps computers understand the structure and meaning of written language.
# ========================================


# ========================================
# POS tag list:
# ========================================

# CC	coordinating conjunction
# CD	cardinal digit
# DT	determiner
# EX	existential there (like: "there is" ... think of it like "there exists")
# FW	foreign word
# IN	preposition/subordinating conjunction
# JJ	adjective	'big'
# JJR	adjective, comparative	'bigger'
# JJS	adjective, superlative	'biggest'
# LS	list marker	1)
# MD	modal	could, will
# NN	noun, singular 'desk'
# NNS	noun plural	'desks'
# NNP	proper noun, singular	'Harrison'
# NNPS	proper noun, plural	'Americans'
# PDT	predeterminer	'all the kids'
# POS	possessive ending	parent\'s
# PRP	personal pronoun	I, he, she
# PRP$	possessive pronoun	my, his, hers
# RB	adverb	very, silently,
# RBR	adverb, comparative	better
# RBS	adverb, superlative	best
# RP	particle	give up
# TO	to	go 'to' the store.
# UH	interjection	errrrrrrrm
# VB	verb, base form	take
# VBD	verb, past tense	took
# VBG	verb, gerund/present participle	taking
# VBN	verb, past participle	taken
# VBP	verb, sing. present, non-3d	take
# VBZ	verb, 3rd person sing. present	takes
# WDT	wh-determiner	which
# WP	wh-pronoun	who, what
# WP$	possessive wh-pronoun	whose
# WRB	wh-abverb	where, when
# ========================================


# Load the training text and the sample text
train_text = state_union.raw("2005-GWBush.txt")
sample_text = state_union.raw("2006-GWBush.txt")

# Display both texts
print("Train Text:")
print(train_text)

print("\nSample Text:")
print(sample_text)

# Create a sentence tokenizer trained on the training text
custom_sent_tokenizer = PunktSentenceTokenizer(train_text)

# Split the sample text into individual sentences
tokenized = custom_sent_tokenizer.tokenize(sample_text)

def process_content():
    
    try:
        # Process each sentence
        for i in tokenized:
            # Split the sentence into individual words
            words = nltk.word_tokenize(i)

            # Assign a grammatical tag to each word
            tagged = nltk.pos_tag(words)
            print(tagged)

    except Exception as e:
        print(str(e))


# Run the function
process_content()
