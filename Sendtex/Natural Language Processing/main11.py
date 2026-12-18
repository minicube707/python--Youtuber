import random

import nltk
from nltk.corpus import movie_reviews

# ========================================
# CONVERTING WORDS TO FEATURES
# ========================================
# Converting words into features means transforming text into numerical values that a computer can understand and process.
# Since machines cannot directly understand human language, words need to be represented in a numerical format.
# This process allows machine learning models to analyse text, identify patterns and understand the meaning
# of words more effectively.
# ========================================


# Load movie reviews and their corresponding categories (positive or negative)
print("Loading movie reviews dataset...")

documents = [(list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]

print("Dataset successfully loaded!")
print("Total number of reviews:", len(documents))

# Shuffle the documents randomly to mix positive and negative reviews
random.shuffle(documents)

# Create a list containing all words from the movie reviews
print("\nExtracting words from the reviews...")

all_words = []

for w in movie_reviews.words():
    all_words.append(w.lower())

print("Total number of words:", len(all_words))


# Calculate the frequency of each word in the corpus
print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Total number of unique words:", len(all_words))


# Select the 3,000 most frequent words as features
print("\nSelecting the most frequent words...")
word_features = list(all_words.keys())[:3000]

print("Number of selected features:", len(word_features))


# Define a function to identify which selected words appear in a review
def find_features(document):

    words = set(document)
    features = {}

    # Check whether each selected word is present in the document
    for w in word_features:
        features[w] = (w in words)

    return features


# Test the feature extraction function on one negative review
print("\nTesting feature extraction...")
example_features = find_features(movie_reviews.words('neg/cv000_29416.txt'))

print("Example review features:")
print(example_features)


# Extract features from all reviews and associate them with their categories
print("\nCreating the feature sets...")
featuresets = [(find_features(rev), category) for (rev, category) in documents]

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# Display an example of a feature set
print("\nExample feature set:")
print("Category:", featuresets[0][1])
print("Number of features:", len(featuresets[0][0]))

print("\nText classification data preparation completed!")
