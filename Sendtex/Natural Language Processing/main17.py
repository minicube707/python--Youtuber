import random
import pickle
import os
import nltk

from statistics import mode

from nltk.classify.scikitlearn import SklearnClassifier
from nltk.classify import ClassifierI
from nltk.tokenize import word_tokenize

from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import SVC, LinearSVC, NuSVC


# ========================================
# IMPROVING TRAINING DATA
# ========================================
# Improving training data is a crucial step in enhancing the accuracy, reliability, and fairness of a Machine Learning (ML) model.
# The quality of the training dataset directly impacts the model's ability to learn patterns and make accurate predictions on unseen data.
# To improve training data, it is important to collect diverse, representative,
# and high-quality samples while removing duplicates, correcting labeling errors, and handling missing or inconsistent values.
# Data balancing techniques, such as oversampling and undersampling,
# can also be used to reduce class imbalances and ensure that all categories are adequately represented.
# Additionally, data augmentation can increase dataset diversity and help prevent overfitting.
# Continuously reviewing and updating the training dataset allows the model to generalize better,
# improve its performance, and produce more reliable results.
# ========================================


# ========================================
# VOTING CLASSIFIER
# ========================================
# This custom classifier implements a majority voting strategy.
# It combines predictions from several independent classifiers
# and selects the category receiving the most votes.
#
# The confidence method measures the agreement between models
# by calculating the proportion of votes supporting the majority
# prediction. A higher score indicates stronger agreement,
# but does not necessarily mean that the prediction is correct.
# ========================================

class VoteClassifier(ClassifierI):

    def __init__(self, *classifiers):
        self._classifiers = classifiers

    def classify(self, features):

        votes = []

        for c in self._classifiers:
            v = c.classify(features)
            votes.append(v)

        return mode(votes)

    def confidence(self, features):

        votes = []

        for c in self._classifiers:
            votes.append(c.classify(features))

        majority = mode(votes)

        choice_votes = votes.count(majority)

        return choice_votes / len(votes)


# ========================================
# LOADING THE DATASET
# ========================================
# The NLTK Movie Reviews dataset is used as the main data source.
# It contains movie reviews classified into two sentiment
# categories: positive and negative.
#
# Each document is stored as a pair containing its words
# and its corresponding sentiment label.
#
# The original class distribution is displayed to understand
# how the dataset is distributed between both categories.
# ========================================

short_pos = open("short_reviews/positive.txt","r").read()
short_neg = open("short_reviews/negative.txt","r").read()

documents = []

for r in short_pos.split('\n'):
    documents.append( (r, "pos") )

for r in short_neg.split('\n'):
    documents.append( (r, "neg") )

all_words = []

short_pos_words = word_tokenize(short_pos)
short_neg_words = word_tokenize(short_neg)

for w in short_pos_words:
    all_words.append(w.lower())

for w in short_neg_words:
    all_words.append(w.lower())

# ========================================
# WORD FREQUENCY DISTRIBUTION
# ========================================
# A frequency distribution is calculated to determine how
# often each word appears throughout the dataset.
#
# This information helps identify the most frequently
# occurring words, which will be selected as features
# for the sentiment classification models.
# ========================================

print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Word frequency calculation completed!")
print("Total number of unique words:", len(all_words))


# ========================================
# FEATURE SELECTION
# ========================================
# The 5,000 most frequent words are selected to create
# the vocabulary used by the classification algorithms.
#
# Limiting the number of features reduces the dimensionality
# of the dataset and helps control computational complexity.
#
# Each selected word represents a potential indicator
# that can help distinguish positive from negative reviews.
# ========================================

print("\nSelecting the 5,000 most frequent words...")
word_features = list(all_words.keys())[:5000]

print("Feature selection completed!")
print("Number of selected features:", len(word_features))


# ========================================
# FEATURE EXTRACTION
# ========================================
# This function transforms an individual review into
# a structured dictionary of Boolean features.
#
# Each selected word is represented by True if it appears
# in the review and False otherwise.
#
# This approach focuses on word presence rather than
# the number of times a word appears in the review.
# ========================================

def find_features(document):
    words = word_tokenize(document)
    features = {}

    for w in word_features:
        features[w] = (w in words)

    return features


# ========================================
# CREATING THE FEATURE SETS
# ========================================
# The feature extraction function is applied to every review.
#
# Each review is converted into a feature dictionary while
# keeping its original sentiment label.
#
# These feature sets provide the input data required
# by the different Machine Learning algorithms.
# ========================================

print("\nCreating the feature sets...")
featuresets = [(find_features(review), category) for (review, category) in documents]
random.shuffle(featuresets)

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# ========================================
# TRAINING AND TESTING SPLIT
# ========================================
# Divide the dataset into two separate groups:
# - Training set: used to train the classification models.
# - Testing set: used to evaluate their performance on unseen reviews.
# The first 10,000 reviews are used for training, while the remaining reviews
# are reserved for testing.
# ========================================

print("\nSplitting dataset...")
training_set = featuresets[:10_000]
testing_set =  featuresets[10_000:]


# ========================================
# EVALUATING THE CLASSIFIER
# ========================================
# Evaluate the original NLTK Naive Bayes classifier using the testing set.
# Accuracy measures the percentage of reviews that are correctly classified.
# Display the 15 most informative features to understand which words
# have the strongest influence on the classifier's predictions.
# ========================================

classifier = nltk.NaiveBayesClassifier.train(training_set)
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


# ========================================
# CREATING THE VOTING CLASSIFIER
# ========================================
# Combine all the previously trained classifiers into a single ensemble model.
# Each classifier independently predicts the sentiment of a review.
# The VoteClassifier then uses majority voting to determine the final prediction.
# This allows the final model to benefit from the different learning approaches
# used by the individual classifiers.
# ========================================

voted_classifier = VoteClassifier(
    classifier,
    NuSVC_classifier,
    LinearSVC_classifier,
    SVC_classifier,
    SGDClassifier_classifier,
    MNB_classifier,
    BernoulliNB_classifier,
    LogisticRegression_classifier
)


# ========================================
# EVALUATING THE VOTING CLASSIFIER
# ========================================
# Evaluate the ensemble model using the testing dataset.
# Its accuracy represents the percentage of correctly classified reviews
# after combining the predictions of all seven individual classifiers.
# Comparing this result with the individual accuracies helps determine
# whether combining multiple models improves classification performance.
# ========================================

print("voted_classifier accuracy percent:", (nltk.classify.accuracy(voted_classifier, testing_set)) * 100)