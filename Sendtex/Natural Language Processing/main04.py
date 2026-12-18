import nltk
from nltk.corpus import state_union
from nltk.tokenize import PunktSentenceTokenizer

# ========================================
# CHUNKING
# ========================================
# Chunking is a Natural Language Processing (NLP) technique used to group words into meaningful phrases based
# on their grammatical roles (POS tags). In Python, the NLTK library provides RegexpParser(),
# which uses regular expressions to identify groups of words, such as noun phrases or verb phrases.
# Chunking helps analyse sentence structure by identifying groups of related words without breaking the sentence
# into a complete grammatical tree.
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
            
            # Define a grammar to identify specific word patterns
            chunkGram = r"""Chunk: {<RB.?>*<VB.?>*<NNP>+<NN>?}"""

            # Create a chunk parser using the defined grammar
            chunkParser = nltk.RegexpParser(chunkGram)

            # Apply the parser to the tagged words
            chunked = chunkParser.parse(tagged)
            print(chunked)

            # Print only the subtrees labelled as "Chunk"
            for subtree in chunked.subtrees(filter=lambda t: t.label() == 'Chunk'):
                print(subtree)

            chunked.draw()

    except Exception as e:
        print(str(e))


# Run the function
process_content()
