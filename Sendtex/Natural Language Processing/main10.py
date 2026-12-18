import random

import nltk
from nltk.corpus import movie_reviews

# ========================================
# TEXT CLASSIFICATION
# ========================================
# Text Classification is a Natural Language Processing (NLP) technique used to automatically
# assign predefined categories or labels to textual data. It allows computers to analyse written
# content and classify it according to its meaning or characteristics.
# Ultimately, text classification can be applied to sentiment analysis, spam detection, news categorization,
# and many other NLP applications.
# ========================================


# Load movie reviews and their corresponding categories (positive or negative)
print("Loading movie reviews dataset...")

documents = [(list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]

# Shuffle the documents randomly to mix positive and negative reviews
random.shuffle(documents)

print("\nDataset successfully loaded!")
print("Total number of reviews:", len(documents))

# Display one randomly selected review and its category
print("\nExample of a movie review:")
print(documents[1])


# Create an empty list to store all words from the movie reviews
print("\nExtracting all words from the movie reviews...")

all_words = []

for w in movie_reviews.words():
    all_words.append(w.lower())

print("Total number of words:", len(all_words))


# Calculate the frequency distribution of all words
# FreqDist counts how many times each word appears
print("\nCalculating word frequency distribution...")

all_words = nltk.FreqDist(all_words)

# Display the 15 most frequently used words
print("\nThe 15 most common words in the dataset are:")
print(all_words.most_common(15))


# Check how many times the word "stupid" appears in the dataset
print("\nChecking the frequency of the word 'stupid':")
print("The word 'stupid' appears", all_words["stupid"], "times.")