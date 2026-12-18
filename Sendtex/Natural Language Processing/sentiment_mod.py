import nltk
import random
import pickle
from statistics import mode

from nltk.classify.scikitlearn import SklearnClassifier
from nltk.classify import ClassifierI
from nltk.tokenize import word_tokenize

from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import SVC, LinearSVC, NuSVC


# ========================================
# VOTING CLASSIFIER
# ========================================
# The VoteClassifier combines the predictions of multiple
# Machine Learning models into a single classification result.
#
# Instead of relying on only one algorithm, it uses an ensemble
# approach where each classifier contributes one vote.
#
# The final prediction corresponds to the most frequently
# predicted sentiment among all the classifiers.
# ========================================

class VoteClassifier(ClassifierI):
    def __init__(self, *classifiers):
        self._classifiers = classifiers

    # Collect predictions from all classifiers and return
    # the sentiment category that receives the majority of votes.
    def classify(self, features):
        votes = []
        for c in self._classifiers:
            v = c.classify(features)
            votes.append(v)
        return mode(votes)

    # Calculate the confidence of the ensemble prediction.
    # Confidence represents the proportion of classifiers
    # that agree with the final majority prediction.
    def confidence(self, features):
        votes = []
        for c in self._classifiers:
            v = c.classify(features)
            votes.append(v)

        choice_votes = votes.count(mode(votes))
        conf = choice_votes / len(votes)
        return conf


# ========================================
# LOADING THE PROCESSED DATA
# ========================================
# Load the documents previously extracted from the dataset.
# Each document contains a movie review and its sentiment label.
#
# The selected vocabulary is also loaded to ensure that the
# feature extraction process uses exactly the same words
# as the ones used during model training.
#
# Pickle files allow previously processed data to be reused
# without repeating the entire preprocessing stage.
# ========================================

documents_f = open("pickled_algos/documents.pickle", "rb")
documents = pickle.load(documents_f)
documents_f.close()


word_features5k_f = open("pickled_algos/word_features5k.pickle", "rb")
word_features = pickle.load(word_features5k_f)
word_features5k_f.close()


# ========================================
# FEATURE EXTRACTION
# ========================================
# Convert a review into a dictionary of Boolean features
# using the vocabulary loaded from the previous training stage.
#
# Each selected word is represented by True if it appears
# in the review and False otherwise.
#
# Using the same feature extraction method as during training
# ensures that new reviews are represented consistently
# with the data used to train the classifiers.
# ========================================

def find_features(document):
    words = word_tokenize(document)
    features = {}

    for w in word_features:
        features[w] = (w in words)

    return features


# ========================================
# LOADING THE FEATURE SETS
# ========================================
# Load the previously generated feature sets containing
# the processed reviews and their corresponding sentiment labels.
#
# The dataset is shuffled before being divided into training
# and testing subsets.
#
# The testing set is kept separate from the training set
# to evaluate the classifiers on unseen examples.
# ========================================

featuresets_f = open("pickled_algos/featuresets.pickle", "rb")
featuresets = pickle.load(featuresets_f)
featuresets_f.close()

random.shuffle(featuresets)
if __name__ == '__main__':
    print(len(featuresets))

testing_set = featuresets[10_000:]
training_set = featuresets[:10_000]


# ========================================
# LOADING THE TRAINED CLASSIFIERS
# ========================================
# Load the Machine Learning models that were trained and saved
# during the previous training stage.
#
# Each classifier uses a different algorithm, allowing us
# to combine several classification approaches.
#
# Loading the saved models avoids having to train them again
# every time we want to perform sentiment analysis.
# ========================================

open_file = open("pickled_algos/originalnaivebayes5k.pickle", "rb")
classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/MNB_classifier5k.pickle", "rb")
MNB_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/BernoulliNB_classifier5k.pickle", "rb")
BernoulliNB_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/LogisticRegression_classifier5k.pickle", "rb")
LogisticRegression_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/SGDC_classifier5k.pickle", "rb")
SGDC_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/SVC_classifier5k.pickle", "rb")
SVC_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/LinearSVC_classifier5k.pickle", "rb")
LinearSVC_classifier = pickle.load(open_file)
open_file.close()


open_file = open("pickled_algos/NuSVC_classifier5k.pickle", "rb")
NuSVC_classifier = pickle.load(open_file)
open_file.close()


# ========================================
# CREATING THE ENSEMBLE CLASSIFIER
# ========================================
# Combine the different trained models into a single
# voting classifier.
#
# Each model independently predicts whether a review
# expresses positive or negative sentiment.
#
# The ensemble then uses majority voting to determine
# the final prediction.
#
# Combining several algorithms can help reduce the impact
# of individual model errors and provide more robust predictions.
# ========================================

voted_classifier = VoteClassifier(
    classifier,
    NuSVC_classifier,
    LinearSVC_classifier,
    SVC_classifier,
    SGDC_classifier,
    MNB_classifier,
    BernoulliNB_classifier,
    LogisticRegression_classifier
)


# ========================================
# SENTIMENT ANALYSIS FUNCTION
# ========================================
# This function provides the main interface for performing
# sentiment analysis on a new text.
#
# The input review is first transformed into a feature dictionary
# using the same vocabulary and preprocessing approach as during training.
#
# The voting classifier then predicts the sentiment category
# and calculates the level of agreement between the models.
#
# The function returns two values:
# - The predicted sentiment (positive or negative).
# - The confidence score, based on the proportion of classifiers
#   that agree with the majority prediction.
# ========================================

def sentiment(text):
    feats = find_features(text)
    return voted_classifier.classify(feats), voted_classifier.confidence(feats)
