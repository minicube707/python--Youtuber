import random
import pickle
import os
import nltk

from scipy.sparse import csr_matrix
import numpy as np

from statistics import mode

from nltk.classify.scikitlearn import SklearnClassifier
from nltk.classify import ClassifierI
from nltk.tokenize import word_tokenize

from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import SVC, LinearSVC, NuSVC


# ========================================
# SPARSE MATRIX
# ========================================
# A sparse matrix is a matrix in which most of the elements are equal to zero. Instead of storing all the values,
# a sparse matrix only stores the non-zero elements, which helps reduce memory usage and improve computational efficiency.
# Sparse matrices are commonly used in machine learning, data science, and computer science,
# especially when working with large datasets. For example, in text classification,
# a document can be represented as a matrix where most words do not appear in every document, resulting in many zero values.
# One of the main advantages of sparse matrices is that they save storage space and make calculations faster.
# However, they require specific data structures and techniques to be handled efficiently.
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

class VoteClassifier:

    def __init__(self, *classifiers):
        self._classifiers = classifiers

    def classify(self, nltk_features, sparse_features):

        votes = []

        for c in self._classifiers:

            if isinstance(c, nltk.NaiveBayesClassifier):
                v = c.classify(nltk_features)

            else:
                v = c.predict(sparse_features)[0]

            votes.append(v)
        return mode(votes)

    def confidence(self, nltk_features, sparse_features):

        votes = []

        for c in self._classifiers:

            if isinstance(c, nltk.NaiveBayesClassifier):
                v = c.classify(nltk_features)

            else:
                v = c.predict(sparse_features)[0]

            votes.append(v)
        majority = mode(votes)
        return votes.count(majority) / len(votes)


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
# TRAINING AND TESTING DATA CONVERSION
# ========================================
# The training and testing datasets are converted into
# NumPy arrays with a 32-bit integer (int32) data type.
#
# Boolean feature values are transformed into integers:
# True becomes 1 and False becomes 0.
#
# The resulting feature matrices are then converted into
# Compressed Sparse Row (CSR) format.
#
# Sparse matrices reduce memory consumption by storing
# only non-zero values, making them more efficient when
# working with high-dimensional and sparse text datasets.
#
# The original NLTK feature sets are preserved to ensure
# compatibility with NLTK-based classifiers, while the
# sparse matrices are used for scikit-learn models.
# ========================================

print("\nSplitting dataset...")
training_set = featuresets[:10_000]
testing_set = featuresets[10_000:]

# Preserve original NLTK feature sets
testing_set_nltk = testing_set
training_set_nltk = training_set

# Convert features to int32 sparse matrices
X_train = csr_matrix(np.array([[int(value) for value in features.values()] for features, category in training_set], dtype=np.int32))
y_train = np.array([category for features, category in training_set])

X_test = csr_matrix(np.array([[int(value) for value in features.values()] for features, category in testing_set], dtype=np.int32))
y_test = np.array([category for features, category in testing_set])

print("Training set:", X_train.shape, X_train.dtype)
print("Testing set:", X_test.shape, X_test.dtype)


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

MNB_classifier = MultinomialNB()
MNB_classifier.fit(X_train, y_train)
print("MNB accuracy:", MNB_classifier.score(X_test, y_test) * 100)


# ========================================
# BERNOULLI NAIVE BAYES
# ========================================
# Bernoulli Naive Bayes is another probabilistic classification algorithm.
# Unlike Multinomial Naive Bayes, it focuses on whether a word is present
# or absent in a review rather than how frequently it appears.
# ========================================

BernoulliNB_classifier = BernoulliNB()
BernoulliNB_classifier.fit(X_train, y_train)
print("BernoulliNB_classifier accuracy percent:", BernoulliNB_classifier.score(X_test, y_test) * 100)


# ========================================
# LOGISTIC REGRESSION
# ========================================
# Logistic Regression is a supervised learning algorithm used for classification.
# It estimates the probability that a review belongs to a particular sentiment
# category and assigns the class with the highest predicted probability.
# ========================================

LogisticRegression_classifier = LogisticRegression()
LogisticRegression_classifier.fit(X_train, y_train)
print("LogisticRegression_classifier accuracy percent:", LogisticRegression_classifier.score(X_test, y_test) * 100)


# ========================================
# STOCHASTIC GRADIENT DESCENT (SGD)
# ========================================
# SGDClassifier uses Stochastic Gradient Descent to optimize a classification model.
# It updates the model parameters using individual training samples or small batches.
# This approach can be efficient when working with large datasets.
# ========================================

SGDClassifier_classifier = SGDClassifier()
SGDClassifier_classifier.fit(X_train, y_train)
print("SGDClassifier_classifier accuracy percent:", SGDClassifier_classifier.score(X_test, y_test) * 100)


# ========================================
# SUPPORT VECTOR CLASSIFIER (SVC)
# ========================================
# Support Vector Classifier is based on the Support Vector Machine algorithm.
# It attempts to find an optimal decision boundary that separates positive
# and negative reviews while maximizing the margin between the two classes.
# ========================================

SVC_classifier = SVC()
SVC_classifier.fit(X_train, y_train)
print("SVC_classifier accuracy percent:", SVC_classifier.score(X_test, y_test) * 100)


# ========================================
# LINEAR SUPPORT VECTOR CLASSIFIER
# ========================================
# LinearSVC is a linear version of the Support Vector Machine algorithm.
# It finds a linear decision boundary to distinguish between positive
# and negative reviews. It is often suitable for high-dimensional text data.
# ========================================

LinearSVC_classifier = LinearSVC()
LinearSVC_classifier.fit(X_train, y_train)
print("LinearSVC_classifier accuracy percent:", LinearSVC_classifier.score(X_test, y_test) * 100)


# ========================================
# NU SUPPORT VECTOR CLASSIFIER
# ========================================
# NuSVC is another Support Vector Machine implementation.
# It uses a parameter called nu to control aspects of the model,
# including the number of support vectors and training errors.
# It provides another approach for comparing SVM-based classification models.
# ========================================

NuSVC_classifier = NuSVC()
NuSVC_classifier.fit(X_train, y_train)
print("NuSVC_classifier accuracy percent:", NuSVC_classifier.score(X_test, y_test) * 100)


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

votes = [voted_classifier.classify(testing_set_nltk[i][0], X_test[i]) for i in range(len(testing_set_nltk))]
accuracy = np.mean(np.array(votes) == y_test)
print("voted_classifier accuracy percent:", accuracy * 100)