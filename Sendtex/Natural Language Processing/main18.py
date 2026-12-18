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
# MODULE FOR SENTIMENT
# ========================================


# ========================================
# LOADING THE DATASET
# ========================================
# The dataset consists of movie reviews divided into two sentiment
# categories: positive and negative.
#
# Each review is stored together with its corresponding sentiment label.
# Before training the models, the reviews are processed to identify
# relevant words that can be used as features.
#
# Part-of-speech tagging is applied to identify adjectives, as they
# often contain useful information about the sentiment expressed
# in a movie review.
# ========================================

short_pos = open("short_reviews/positive.txt","r").read()
short_neg = open("short_reviews/negative.txt","r").read()

# Initialize the lists used to store the reviews and extracted words.
all_words = []
documents = []

# Select adjectives as the only word type used for feature extraction.
# Other possible categories include adverbs (R) and verbs (V).
allowed_word_types = ["J"]

# Process positive reviews and extract adjectives.
for p in short_pos.split('\n'):
    documents.append((p, "pos"))
    words = word_tokenize(p)
    pos = nltk.pos_tag(words)

    for w in pos:
        if w[1][0] in allowed_word_types:
            all_words.append(w[0].lower())


# Process negative reviews using the same preprocessing approach.
# Using the same procedure for both categories ensures consistency
# when building the vocabulary.
for p in short_neg.split('\n'):
    documents.append((p, "neg"))
    words = word_tokenize(p)
    pos = nltk.pos_tag(words)

    for w in pos:
        if w[1][0] in allowed_word_types:
            all_words.append(w[0].lower())


# Create a directory to store the processed data and trained models.
# Saving intermediate results avoids having to repeat the entire
# preprocessing stage every time the program is executed.
if not os.path.exists("pickled_algos"):
    os.mkdir("pickled_algos")

save_documents = open("pickled_algos/documents.pickle","wb")
pickle.dump(documents, save_documents)
save_documents.close()


# ========================================
# WORD FREQUENCY DISTRIBUTION
# ========================================
# Calculate how frequently each extracted adjective appears
# across the entire collection of movie reviews.
#
# This distribution provides an overview of the vocabulary
# and makes it possible to identify the most common words.
# These words will later be used to represent the reviews
# during the classification process.
# ========================================

print("\nCalculating word frequencies...")
all_words = nltk.FreqDist(all_words)

print("Word frequency calculation completed!")
print("Total number of unique words:", len(all_words))


# ========================================
# FEATURE SELECTION
# ========================================
# Select the 5,000 most frequent words to build the vocabulary
# used by the classification algorithms.
#
# Selecting a limited number of features reduces the dimensionality
# of the dataset and focuses the models on the most frequently
# occurring words.
#
# The selected vocabulary is also saved so it can be reused
# without repeating the frequency calculation.
# ========================================

print("\nSelecting the 5,000 most frequent words...")
word_features = list(all_words.keys())[:5000]

print("Feature selection completed!")
print("Number of selected features:", len(word_features))

save_word_features = open("pickled_algos/word_features5k.pickle","wb")
pickle.dump(word_features, save_word_features)
save_word_features.close()


# ========================================
# FEATURE EXTRACTION
# ========================================
# Convert each review into a dictionary of Boolean features.
#
# Every word in the selected vocabulary is checked against the review.
# Its value is set to True if the word is present and False otherwise.
#
# This representation allows the classification algorithms to work
# with structured numerical information instead of raw text.
# It also means that the models consider word presence rather
# than the number of times a word appears.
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
# Apply the feature extraction function to every review in the dataset.
#
# Each review is transformed into a dictionary containing its Boolean
# features while retaining its original sentiment label.
#
# The resulting feature sets are shuffled to ensure that the order
# of the original positive and negative reviews does not influence
# the training and testing split.
#
# The processed feature sets are then saved for future use.
# ========================================

print("\nCreating the feature sets...")
featuresets = [(find_features(review), category) for (review, category) in documents]
random.shuffle(featuresets)

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))

save_featuresets = open("pickled_algos/featuresets.pickle","wb")
pickle.dump(featuresets, save_featuresets)
save_featuresets.close()


# ========================================
# TRAINING AND TESTING SPLIT
# ========================================
# Divide the feature sets into two separate subsets.
#
# The training set is used to teach the algorithms how to identify
# positive and negative sentiment patterns.
#
# The testing set contains reviews that are not used during training.
# It allows us to evaluate how well each model performs on previously
# unseen data.
#
# Using separate datasets helps provide a more realistic evaluation
# of the classification models.
# ========================================

print("\nSplitting dataset...")
training_set = featuresets[:10_000]
testing_set = featuresets[10_000:]


# ========================================
# EVALUATING THE CLASSIFIER
# ========================================
# Train the original NLTK Naive Bayes classifier using the training set.
#
# Its performance is evaluated on the testing set using classification
# accuracy, which represents the percentage of correctly classified reviews.
#
# The most informative features are also displayed to identify which
# words have the strongest influence on the classifier's decisions.
#
# Finally, the trained classifier is saved so it can be loaded again
# without having to retrain the model.
# ========================================

classifier = nltk.NaiveBayesClassifier.train(training_set)
print("\nOriginal Naive Bayes Algo accuracy percent:", (nltk.classify.accuracy(classifier, testing_set)) * 100)
classifier.show_most_informative_features(15)

save_classifier = open("pickled_algos/originalnaivebayes5k.pickle","wb")
pickle.dump(classifier, save_classifier)
save_classifier.close()


# ========================================
# MULTINOMIAL NAIVE BAYES
# ========================================
# Multinomial Naive Bayes is a probabilistic algorithm commonly
# used for text classification.
#
# It estimates the probability of a sentiment category based on
# the features observed in the training data.
#
# This model is included to compare its classification performance
# with the other Machine Learning algorithms.
# ========================================

MNB_classifier = SklearnClassifier(MultinomialNB(), sparse=False)
MNB_classifier.train(training_set)
print("\nMNB_classifier accuracy percent:", (nltk.classify.accuracy(MNB_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/MNB_classifier5k.pickle","wb")
pickle.dump(MNB_classifier, save_classifier)
save_classifier.close()


# ========================================
# BERNOULLI NAIVE BAYES
# ========================================
# Bernoulli Naive Bayes is another probabilistic classification algorithm.
#
# Unlike Multinomial Naive Bayes, it specifically models the presence
# or absence of individual features.
#
# Since our feature extraction process already produces Boolean values,
# this algorithm is particularly relevant for this classification task.
# ========================================

BernoulliNB_classifier = SklearnClassifier(BernoulliNB(), sparse=False)
BernoulliNB_classifier.train(training_set)
print("BernoulliNB_classifier accuracy percent:", (nltk.classify.accuracy(BernoulliNB_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/BernoulliNB_classifier5k.pickle","wb")
pickle.dump(BernoulliNB_classifier, save_classifier)
save_classifier.close()


# ========================================
# LOGISTIC REGRESSION
# ========================================
# Logistic Regression is a supervised learning algorithm used
# to estimate the probability of a review belonging to a given class.
#
# It learns relationships between the extracted features and
# the sentiment labels during training.
#
# The model is then evaluated to determine how effectively
# it distinguishes positive reviews from negative ones.
# ========================================

LogisticRegression_classifier = SklearnClassifier(LogisticRegression(), sparse=False)
LogisticRegression_classifier.train(training_set)
print("LogisticRegression_classifier accuracy percent:", (nltk.classify.accuracy(LogisticRegression_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/LogisticRegression_classifier5k.pickle","wb")
pickle.dump(LogisticRegression_classifier, save_classifier)
save_classifier.close()


# ========================================
# STOCHASTIC GRADIENT DESCENT (SGD)
# ========================================
# SGDClassifier uses Stochastic Gradient Descent to optimize
# the parameters of a classification model.
#
# Instead of calculating updates using the entire dataset at once,
# it updates the model incrementally using individual samples.
#
# This optimization approach can be computationally efficient,
# especially when working with large datasets.
# ========================================

SGDC_classifier = SklearnClassifier(SGDClassifier(), sparse=False)
SGDC_classifier.train(training_set)
print("SGDC_classifier accuracy percent:", (nltk.classify.accuracy(SGDC_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/SGDC_classifier5k.pickle","wb")
pickle.dump(SGDC_classifier, save_classifier)
save_classifier.close()


# ========================================
# SUPPORT VECTOR CLASSIFIER (SVC)
# ========================================
# Support Vector Classifier is based on the Support Vector Machine
# algorithm.
#
# It attempts to find a decision boundary that separates the two
# sentiment categories while maximizing the margin between them.
#
# This makes it possible to classify reviews according to the
# patterns identified in their extracted features.
# ========================================

SVC_classifier = SklearnClassifier(SVC(), sparse=False)
SVC_classifier.train(training_set)
print("SVC_classifier accuracy percent:", (nltk.classify.accuracy(SVC_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/SVC_classifier5k.pickle","wb")
pickle.dump(SVC_classifier, save_classifier)
save_classifier.close()


# ========================================
# LINEAR SUPPORT VECTOR CLASSIFIER
# ========================================
# LinearSVC is a linear implementation of the Support Vector Machine
# algorithm.
#
# It searches for a linear decision boundary that separates positive
# and negative reviews in the feature space.
#
# Linear models are often effective for text classification because
# text datasets typically contain a large number of features.
# ========================================

LinearSVC_classifier = SklearnClassifier(LinearSVC(), sparse=False)
LinearSVC_classifier.train(training_set)
print("LinearSVC_classifier accuracy percent:", (nltk.classify.accuracy(LinearSVC_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/LinearSVC_classifier5k.pickle","wb")
pickle.dump(LinearSVC_classifier, save_classifier)
save_classifier.close()


# ========================================
# NU SUPPORT VECTOR CLASSIFIER
# ========================================
# NuSVC is another implementation of the Support Vector Machine algorithm.
#
# It introduces a parameter called nu, which controls aspects of the
# model, including the proportion of support vectors and training errors.
#
# This provides an additional SVM-based approach to compare with
# the standard SVC and LinearSVC classifiers.
# ========================================

NuSVC_classifier = SklearnClassifier(NuSVC(), sparse=False)
NuSVC_classifier.train(training_set)
print("NuSVC_classifier accuracy percent:", (nltk.classify.accuracy(NuSVC_classifier, testing_set)) * 100)

save_classifier = open("pickled_algos/NuSVC_classifier5k.pickle","wb")
pickle.dump(NuSVC_classifier, save_classifier)
save_classifier.close()
