import nltk
from nltk.corpus import state_union
from nltk.tokenize import PunktSentenceTokenizer

# ========================================
# NAMED ENTITY RECOGNITION
# ========================================
# Named Entity Recognition (NER) is a technique used in Natural Language Processing (NLP) to identify and classify
# important information in a text. It allows computers to recognize entities such as people, places, organizations,
# dates and monetary values. With the NLTK library in Python, we can automatically detect named entities
# in a sentence and classify them into different categories. This technique is useful for extracting
# important information and understanding the meaning of text.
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
            # Tokenize the sentence into individual words
            words = nltk.word_tokenize(i)

            # Assign a grammatical tag to each word
            tagged = nltk.pos_tag(words)
            
            # Identify named entities in the sentence
            namedEnt = nltk.ne_chunk(tagged, binary=True)
            namedEnt.draw()

    except Exception as e:
        print(str(e))


# Run the function
process_content()


# NE Type and Examples
# ORGANIZATION - Georgia-Pacific Corp., WHO
# PERSON - Eddy Bonte, President Obama
# LOCATION - Murray River, Mount Everest
# DATE - June, 2008-06-29
# TIME - two fifty a m, 1:30 p.m.
# MONEY - 175 million Canadian Dollars, GBP 10.40
# PERCENT - twenty pct, 18.75 %
# FACILITY - Washington Monument, Stonehenge
# GPE - South East Asia, Midlothian