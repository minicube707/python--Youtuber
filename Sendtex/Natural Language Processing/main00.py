import nltk
from nltk.tokenize import sent_tokenize, word_tokenize

# Web Site
# https://pythonprogramming.net/tokenizing-words-sentences-nltk-tutorial/


# nltk.download()

# Corpus 
# - Body of text, singular. Corpora is the plural of this. Example: A collection of medical journals

# Lexicon 
# - Words and their meanings. Example: English dictionary. Consider, however, that various fields will have different lexicons. 
# For example: To a financial investor, the first meaning for the word "Bull" is someone who is confident about the market, 
# as compared to the common English lexicon, where the first meaning for the word "Bull" is an animal. 
# As such, there is a special lexicon for financial investors, doctors, children, mechanics, and so on.

# Token 
# - Each "entity" that is a part of whatever was split up based on rules. 
# For examples, each word is a token when a sentence is "tokenized" into words. 
# Each sentence can also be a token, if you tokenized the sentences out of a paragraph.


# ========================================
# TOKENIZE
# ========================================
# Tokenization is the process of breaking down a text into smaller units called tokens.
# These tokens can be individual words, punctuation marks, or characters.
# In Natural Language Processing (NLP), tokenization is an important preprocessing step that
# helps computers analyze and understand text.
# For example, the sentence "I love machine learning!" can be split into ["I", "love", "machine", "learning", "!"].
# ========================================

EXAMPLE_TEXT = "Hello Mr. Smith, how are you doing today? The weather is great, and Python is awesome. The sky is pinkish-blue. You shouldn't eat cardboard."

print("Sent Tokenize:")
print(sent_tokenize(EXAMPLE_TEXT))

print("\nWord Tokenize:")
print(word_tokenize(EXAMPLE_TEXT))

for i in word_tokenize(EXAMPLE_TEXT):
    print(i)