import random
import pickle
import os

import nltk
from nltk.corpus import movie_reviews

# ========================================
# SAVING CLASSIFIER WITH PICKLE
# ========================================
# Saving a classifier with Pickle in Python allows us to store a trained machine learning model
# so that it can be reused later without having to train it again.
# Pickle is a built-in Python module that converts Python objects, such as a classifier, into a binary file.
# This file can then be loaded whenever needed to make new predictions.
# Saving a model with Pickle is useful because it saves time, makes the model easier to reuse,
# and allows it to be integrated into other applications.
# However, it is important to only load trusted Pickle files for security reasons.
# ========================================


# Load the movie reviews dataset and their corresponding categories.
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
# This helps identify the most frequently used words.

print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Word frequency calculation completed!")
print("Total number of unique words:", len(all_words))


# Select the 3,000 most frequent words.
# These words will be used as features by the classifier.

print("\nSelecting the 3,000 most frequent words...")
word_features = list(all_words.keys())[:3000]

print("Feature selection completed!")
print("Number of selected features:", len(word_features))


# Define a function to extract features from a review.
# Each selected word is represented by a Boolean value:
# True if the word is present, False otherwise.

def find_features(document):

    words = set(document)
    features = {}

    for word in word_features:
        features[word] = (word in words)

    return features


# Test the feature extraction function using an example
# from the negative movie reviews.

print("\nTesting the feature extraction function...")
example_features = find_features(movie_reviews.words('neg/cv000_29416.txt'))

print("Feature extraction test completed!")
print("Example review features:")
print(example_features)


# Extract features from every review and associate them
# with their original categories.

print("\nCreating the feature sets...")
featuresets = [(find_features(review), category) for (review, category) in documents]

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# Split the dataset into training and testing sets.
# The first 1,900 reviews are used for training.
# The remaining reviews are used for testing.

print("\nSplitting the dataset...")
training_set = featuresets[:1900]
testing_set = featuresets[1900:]

print("Training set size:", len(training_set))
print("Testing set size:", len(testing_set))


# ========================================
# LOADING OR TRAINING THE CLASSIFIER
# ========================================

# Check whether a previously trained classifier exists.
# If the file exists, load the saved model.
# Otherwise, train a new Naive Bayes classifier.

if os.path.exists("naivebayes.pickle"):

    print("\nLoading the saved Naive Bayes classifier...")
    classifier_f = open("naivebayes.pickle", "rb")
    classifier = pickle.load(classifier_f)
    classifier_f.close()

    print("Classifier successfully loaded!")

else:

    print("\nTraining a new Naive Bayes classifier...")
    classifier = nltk.NaiveBayesClassifier.train(training_set)

    print("Classifier training completed!")

    # Save the trained classifier for future use.
    print("\nSaving the trained classifier...")
    save_classifier = open("naivebayes.pickle", "wb")
    pickle.dump(classifier, save_classifier)
    save_classifier.close()

    print("Classifier successfully saved!")


# ========================================
# EVALUATING THE CLASSIFIER
# ========================================

# Evaluate the classifier using the testing dataset.
# Accuracy represents the percentage of correctly classified reviews.

print("\nEvaluating classifier performance...")
accuracy = nltk.classify.accuracy(classifier, testing_set) * 100

print(f"Classifier accuracy: {accuracy:.2f}%")


# Display the 15 most informative features.
# These words provide the strongest evidence for distinguishing
# between positive and negative reviews.

print("\nDisplaying the 15 most informative features...")
classifier.show_most_informative_features(15)

print("\nMovie review classification process completed successfully!")
