import random
import pickle
import os

import nltk
from nltk.corpus import movie_reviews
from nltk.classify.scikitlearn import SklearnClassifier

from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import SVC, LinearSVC, NuSVC


# ========================================
# SCIKIT-LEARN
# ========================================
# Scikit-learn is a Python library that provides tools for machine learning.
# It includes several algorithms for classification, regression, and clustering.
# In this project, it is used to train and compare different machine learning
# classifiers in order to determine which one performs best for sentiment analysis.
# ========================================


# ========================================
# LOADING THE DATASET
# ========================================
# Load the NLTK movie reviews dataset.
# Each review is associated with a sentiment category:
# either "pos" (positive) or "neg" (negative).
# The reviews will be used to train and evaluate the classifiers.
# ========================================

print("Loading the movie reviews dataset...")

documents = [
    (list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]

print("Dataset successfully loaded!")
print("Total number of reviews:", len(documents))


# ========================================
# SHUFFLING THE DATASET
# ========================================
# Randomly shuffle the reviews to avoid having the positive and negative
# reviews grouped together. This helps create more representative training
# and testing datasets.
# ========================================

random.shuffle(documents)


# ========================================
# WORD EXTRACTION
# ========================================
# Extract all the words from the movie reviews and convert them to lowercase.
# Converting words to lowercase ensures that words with different capitalization
# are treated as the same word (e.g. "Good" and "good").
# ========================================

print("\nExtracting words from the movie reviews...")

all_words = []

for word in movie_reviews.words():
    all_words.append(word.lower())

print("Word extraction completed!")
print("Total number of words:", len(all_words))


# ========================================
# WORD FREQUENCY DISTRIBUTION
# ========================================
# Calculate how frequently each word appears in the entire dataset.
# This frequency distribution will help identify the most commonly used words,
# which will later be selected as features for the classification models.
# ========================================

print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Word frequency calculation completed!")
print("Total number of unique words:", len(all_words))


# ========================================
# FEATURE SELECTION
# ========================================
# Select the 3,000 most frequent words from the dataset.
# These words will serve as features for the classifiers.
# Using a limited number of features reduces the amount of data processed
# and focuses the models on the most frequently occurring vocabulary.
# ========================================

print("\nSelecting the 3,000 most frequent words...")
word_features = list(all_words.keys())[:3000]

print("Feature selection completed!")
print("Number of selected features:", len(word_features))


# ========================================
# FEATURE EXTRACTION FUNCTION
# ========================================
# Define a function that converts a movie review into a feature dictionary.
# Each selected word is represented by a Boolean value:
# True if the word appears in the review, and False otherwise.
# This representation allows the classifiers to work with textual data.
# ========================================

def find_features(document):

    words = set(document)
    features = {}

    for word in word_features:
        features[word] = (word in words)

    return features


# ========================================
# TESTING FEATURE EXTRACTION
# ========================================
# Test the feature extraction function using an example from the negative
# movie reviews. This allows us to check that the function correctly identifies
# the presence or absence of the selected words.
# ========================================

print("\nTesting the feature extraction function...")
example_features = find_features(movie_reviews.words('neg/cv000_29416.txt'))

print("Feature extraction test completed!")
print("Example review features:")
print(example_features)


# ========================================
# CREATING THE FEATURE SETS
# ========================================
# Apply the feature extraction function to every movie review.
# Each review is transformed into a feature dictionary and remains associated
# with its original sentiment category.
# The resulting feature sets will be used by the machine learning algorithms.
# ========================================

print("\nCreating the feature sets...")
featuresets = [(find_features(review), category) for (review, category) in documents]

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# ========================================
# TRAINING AND TESTING SPLIT
# ========================================
# Divide the dataset into two separate groups:
# - Training set: used to train the classification models.
# - Testing set: used to evaluate their performance on unseen reviews.
# The first 1,900 reviews are used for training, while the remaining reviews
# are reserved for testing.
# ========================================

print("\nSplitting the dataset...")
training_set = featuresets[:1900]
testing_set = featuresets[1900:]

print("Training set size:", len(training_set))
print("Testing set size:", len(testing_set))


# ========================================
# LOADING OR TRAINING THE CLASSIFIER
# ========================================
# Check whether a previously trained Naive Bayes classifier has been saved.
# If the pickle file exists, load the model to avoid training it again.
# Otherwise, create a new classifier, train it using the training set,
# and save it for future use.
# ========================================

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

    # Save the trained model using pickle so it can be reused
    # without having to repeat the training process.
    print("\nSaving the trained classifier...")
    save_classifier = open("naivebayes.pickle", "wb")
    pickle.dump(classifier, save_classifier)
    save_classifier.close()
    print("Classifier successfully saved!")


# ========================================
# EVALUATING THE CLASSIFIER
# ========================================
# Evaluate the original NLTK Naive Bayes classifier using the testing set.
# Accuracy measures the percentage of reviews that are correctly classified.
# Display the 15 most informative features to understand which words
# have the strongest influence on the classifier's predictions.
# ========================================

print("\nOriginal Naive Bayes Algo accuracy percent:", (nltk.classify.accuracy(classifier, testing_set)) * 100)
classifier.show_most_informative_features(15)


# ========================================
# MULTINOMIAL NAIVE BAYES
# ========================================
# Multinomial Naive Bayes is a probabilistic classification algorithm
# commonly used for text classification.
# It evaluates word occurrences and their contribution to each sentiment category.
# ========================================

MNB_classifier = SklearnClassifier(MultinomialNB(), sparse=False)
MNB_classifier.train(training_set)
print("\nMNB_classifier accuracy percent:", (nltk.classify.accuracy(MNB_classifier, testing_set)) * 100)


# ========================================
# BERNOULLI NAIVE BAYES
# ========================================
# Bernoulli Naive Bayes is another probabilistic classification algorithm.
# Unlike Multinomial Naive Bayes, it focuses on whether a word is present
# or absent in a review rather than how frequently it appears.
# ========================================

BernoulliNB_classifier = SklearnClassifier(BernoulliNB(), sparse=False)
BernoulliNB_classifier.train(training_set)
print("BernoulliNB_classifier accuracy percent:", (nltk.classify.accuracy(BernoulliNB_classifier, testing_set)) * 100)


# ========================================
# LOGISTIC REGRESSION
# ========================================
# Logistic Regression is a supervised learning algorithm used for classification.
# It estimates the probability that a review belongs to a particular sentiment
# category and assigns the class with the highest predicted probability.
# ========================================

LogisticRegression_classifier = SklearnClassifier(LogisticRegression(), sparse=False)
LogisticRegression_classifier.train(training_set)
print("LogisticRegression_classifier accuracy percent:", (nltk.classify.accuracy(LogisticRegression_classifier, testing_set)) * 100)


# ========================================
# STOCHASTIC GRADIENT DESCENT (SGD)
# ========================================
# SGDClassifier uses Stochastic Gradient Descent to optimize a classification model.
# It updates the model parameters using individual training samples or small batches.
# This approach can be efficient when working with large datasets.
# ========================================

SGDClassifier_classifier = SklearnClassifier(SGDClassifier(), sparse=False)
SGDClassifier_classifier.train(training_set)
print("SGDClassifier_classifier accuracy percent:", (nltk.classify.accuracy(SGDClassifier_classifier, testing_set)) * 100)


# ========================================
# SUPPORT VECTOR CLASSIFIER (SVC)
# ========================================
# Support Vector Classifier is based on the Support Vector Machine algorithm.
# It attempts to find an optimal decision boundary that separates positive
# and negative reviews while maximizing the margin between the two classes.
# ========================================

SVC_classifier = SklearnClassifier(SVC(), sparse=False)
SVC_classifier.train(training_set)
print("SVC_classifier accuracy percent:", (nltk.classify.accuracy(SVC_classifier, testing_set)) * 100)


# ========================================
# LINEAR SUPPORT VECTOR CLASSIFIER
# ========================================
# LinearSVC is a linear version of the Support Vector Machine algorithm.
# It finds a linear decision boundary to distinguish between positive
# and negative reviews. It is often suitable for high-dimensional text data.
# ========================================

LinearSVC_classifier = SklearnClassifier(LinearSVC(), sparse=False)
LinearSVC_classifier.train(training_set)
print("LinearSVC_classifier accuracy percent:", (nltk.classify.accuracy(LinearSVC_classifier, testing_set)) * 100)


# ========================================
# NU SUPPORT VECTOR CLASSIFIER
# ========================================
# NuSVC is another Support Vector Machine implementation.
# It uses a parameter called nu to control aspects of the model,
# including the number of support vectors and training errors.
# It provides another approach for comparing SVM-based classification models.
# ========================================

NuSVC_classifier = SklearnClassifier(NuSVC(), sparse=False)
NuSVC_classifier.train(training_set)
print("NuSVC_classifier accuracy percent:", (nltk.classify.accuracy(NuSVC_classifier, testing_set)) * 100)
