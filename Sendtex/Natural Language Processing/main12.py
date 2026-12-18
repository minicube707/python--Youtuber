import random

import nltk
from nltk.corpus import movie_reviews

# ========================================
# NAIVE BAYES ALGORITHM
# ========================================
# The Naive Bayes classifier is a supervised machine learning algorithm based on Bayes’ Theorem,
# which is used to classify data into different categories.
# It works by calculating the probability that a given observation belongs to a particular class based on its features.
# The algorithm is called "naive" because it assumes that all features are independent of each other,
# even though this is not always true in real-world situations. One of its main advantages is that it is simple,
# fast, and efficient, even when dealing with large datasets. Naive Bayes is commonly used for
# applications such as spam detection, sentiment analysis, and text classification.
# However, its main limitation is that the independence assumption can reduce its accuracy when
# features are strongly related to one another.
# ========================================


# Load the movie reviews dataset and their corresponding categories
# Each review belongs to either the positive or negative category.
print("Loading the movie reviews dataset...")

documents = [
    (list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]

print("Dataset successfully loaded!")
print("Total number of reviews:", len(documents))

# Shuffle the documents randomly to mix positive and negative reviews.
random.shuffle(documents)

# Extract all words from the movie reviews.
print("\nExtracting words from the movie reviews...")
all_words = []

for word in movie_reviews.words():
    all_words.append(word.lower())

print("Word extraction completed!")
print("Total number of words:", len(all_words))


# Calculate the frequency distribution of all words.
# This allows us to identify which words appear most frequently
# throughout the entire dataset.

print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Word frequency calculation completed!")
print("Total number of unique words:", len(all_words))


# Select the 3,000 most frequent words.
# These words will be used as features by the classifier.
# Frequent words are selected because they can help identify
# patterns associated with positive and negative reviews.

print("\nSelecting the 3,000 most frequent words...")
word_features = list(all_words.keys())[:3000]

print("Feature selection completed!")
print("Number of selected features:", len(word_features))


# Define a function to extract features from a review.
# The function checks whether each selected word appears
# in the document and returns a dictionary of Boolean values.

def find_features(document):

    words = set(document)
    features = {}

    # Check whether each selected feature is present in the review.
    # True means the word is present, False means it is absent.
    for word in word_features:
        features[word] = (word in words)

    return features


# Test the feature extraction function using an example
# taken from the negative movie reviews.

print("\nTesting the feature extraction function...")
example_features = find_features(movie_reviews.words('neg/cv000_29416.txt'))

print("Feature extraction test completed!")
print("Example review features:")
print(example_features)


# Extract features from every review in the dataset.
# Each review is converted into a dictionary of Boolean features
# and associated with its original category (positive or negative).

print("\nCreating the feature sets...")
featuresets = [(find_features(review), category) for (review, category) in documents]

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# Split the dataset into training and testing sets.
# The first 1,900 reviews are used to train the classifier.
# The remaining reviews are used to evaluate its performance.

print("\nSplitting the dataset...")
training_set = featuresets[:1900]
testing_set = featuresets[1900:]

print("Training set size:", len(training_set))
print("Testing set size:", len(testing_set))


# Train a Naive Bayes classifier using the training dataset.
#
# Naive Bayes is a probabilistic machine learning algorithm.
# It uses Bayes' theorem to calculate the probability
# that a review belongs to a particular category.
#
# It estimates the probability of a category based on
# the words present in the review.

print("\nTraining the Naive Bayes classifier...")
classifier = nltk.NaiveBayesClassifier.train(training_set)

print("Classifier training completed!")


# Evaluate the classifier using the testing dataset.
# Accuracy represents the percentage of reviews
# that were correctly classified by the model.

print("\nEvaluating classifier performance...")
accuracy = nltk.classify.accuracy(classifier, testing_set) * 100

print(f"Classifier accuracy: {accuracy:.2f}%")


# Display the 15 most informative features.
# These are the words that provide the strongest evidence
# for distinguishing between positive and negative reviews.

print("\nDisplaying the 15 most informative features...")
classifier.show_most_informative_features(15)

print("\nMovie review classification process completed successfully!")
