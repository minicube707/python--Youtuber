import nltk
from nltk.tokenize import sent_tokenize, PunktSentenceTokenizer
from nltk.corpus import gutenberg

# ========================================
# CORPORA
# ========================================
# NLTK (Natural Language Toolkit) provides access to a wide variety of text corpora that can be used for
# Natural Language Processing (NLP) tasks. A corpus is a structured collection of written or
# spoken texts used for linguistic analysis and language processing. NLTK includes several built-in corpora,
# such as Gutenberg, Brown, Reuters, and the Inaugural Address Corpus.
# Each corpus has different types of texts and can be used for different NLP applications,
# such as text classification, tokenization, sentiment analysis, and language modeling.
# In this example, we use the Gutenberg corpus, which contains literary texts from different authors.
# The gutenberg.raw() function allows us to retrieve the complete text of a specific file, in this case,
# the King James Version of the Bible. We then use sentence tokenization to split the text into individual sentences.
# ========================================


# Display the location of the NLTK package on the computer
print("Location of the NLTK package:")
print(nltk.__file__)
# C:\Users\user\AppData\Roaming\nltk_data\corpora

# Load a sample text from the Gutenberg corpus
sample = gutenberg.raw("bible-kjv.txt")

# Tokenize the text into individual sentences
tok = sent_tokenize(sample)

# Display the first five sentences of the text
for x in range(5):
    print(tok[x])