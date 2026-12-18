from nltk.stem import PorterStemmer
from nltk.tokenize import sent_tokenize, word_tokenize

# ========================================
# STEMMING
# ========================================
# Stemming is a technique used in Natural Language Processing (NLP) to reduce words to their root form by removing prefixes or suffixes.
# The main goal is to normalize words and reduce variations that have a similar meaning.
# For example, words like "riding", "rides" and "ride" can be reduced to the same root form.
# This makes text processing faster and more efficient by avoiding unnecessary differences between words.
# One of the most popular algorithms used for stemming is the Porter Stemmer, which was introduced in 1979.
# ========================================

ps = PorterStemmer()

# =================================
#           Example 1
# =================================
example_words = ["python", "pythoner", "pythoning", "pythoned", "pythonly"]

print("Stemming Words: ")
for w in example_words:
    print(ps.stem(w))


# =================================
#           Example 2
# =================================

# Sample sentence
new_text = "It is important to by very pythonly while you are pythoning with python. All pythoners have pythoned poorly at least once."

words = word_tokenize(new_text)

print("\nStemming Words: ")
for w in words:
    print(ps.stem(w))