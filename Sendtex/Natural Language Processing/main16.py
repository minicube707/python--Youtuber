import random
import pickle
import os
import nltk

from collections import Counter
from statistics import mode

from nltk.corpus import movie_reviews
from nltk.classify.scikitlearn import SklearnClassifier
from nltk.classify import ClassifierI

from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.svm import SVC, LinearSVC, NuSVC
from sklearn.metrics import accuracy_score, balanced_accuracy_score, classification_report, confusion_matrix, recall_score, precision_score, f1_score
from sklearn.model_selection import train_test_split


# ========================================
# INVESTIGATING BIAS
# ========================================
# Bias analysis in a Machine Learning (ML) model is an essential step in evaluating its fairness, reliability,
# and overall performance. It aims to identify potential biases in the data, the model's training process,
# and its predictions that could lead to unfair or discriminatory outcomes for certain groups of individuals.
# These biases may arise from imbalanced datasets, historical inequalities, data collection methods,
# or the choice of features used by the model. To assess them, several fairness metrics can be applied,
# such as demographic parity, equal opportunity, and disparate impact,
# by comparing the model's performance across different demographic groups.
# Identifying and mitigating these biases is crucial to ensuring that the ML model produces fair, transparent, and trustworthy predictions.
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

print("\nLoading movie reviews dataset...")

documents = [
    (list(movie_reviews.words(fileid)), category)
    for category in movie_reviews.categories()
    for fileid in movie_reviews.fileids(category)
]

print("Dataset successfully loaded!")
print("Total reviews:", len(documents))

print("\nOriginal dataset distribution:")
print(Counter(category for words, category in documents))


# ========================================
# WORD EXTRACTION
# ========================================
# All words from the movie reviews are collected to build
# a vocabulary representing the language used in the dataset.
#
# Converting words to lowercase ensures that words with
# different capitalization are treated as identical features.
# ========================================

print("\nExtracting words...")

all_words = []

for word in movie_reviews.words():
    all_words.append(word.lower())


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
# The 3,000 most frequent words are selected to create
# the vocabulary used by the classification algorithms.
#
# Limiting the number of features reduces the dimensionality
# of the dataset and helps control computational complexity.
#
# Each selected word represents a potential indicator
# that can help distinguish positive from negative reviews.
# ========================================

print("\nSelecting the 3,000 most frequent words...")
word_features = list(all_words.keys())[:3000]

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

    words = set(word.lower() for word in document)
    features = {}

    for word in word_features:
        features[word] = (word in words)

    return features


# ========================================
# TESTING FEATURE EXTRACTION
# ========================================
# The feature extraction function is tested using an example
# of a negative movie review.
#
# This provides a simple verification that the function
# correctly transforms the original text into a dictionary
# containing Boolean features.
# ========================================

print("\nTesting the feature extraction function...")
example_features = find_features(movie_reviews.words('neg/cv000_29416.txt'))

print("Feature extraction test completed!")
print("Example review features:")
print(example_features)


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

print("Feature sets successfully created!")
print("Total number of feature sets:", len(featuresets))


# ========================================
# TRAINING AND TESTING SPLIT
# ========================================
# The dataset is divided into two separate subsets:
# a training set and a testing set.
#
# The training set contains 90% of the reviews and is used
# to train the classification algorithms.
#
# The remaining 10% is reserved for evaluating the models
# using reviews that were not included during training.
#
# The random_state parameter ensures reproducibility,
# while stratify preserves the original class distribution
# in both subsets.
# ========================================

print("\nSplitting dataset...")

X = [features for features, category in featuresets]
y = [category for features, category in featuresets]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.1,
    random_state=42,
    stratify=y
)

training_set = list(zip(X_train, y_train))
testing_set = list(zip(X_test, y_test))

print("Training set:", len(training_set))
print("Testing set:", len(testing_set))

print("\nTraining distribution:")
print(Counter(y_train))

print("\nTesting distribution:")
print(Counter(y_test))


# ========================================
# NAIVE BAYES CLASSIFIER
# ========================================
# The standard Naive Bayes classifier is trained using
# the training dataset.
#
# It uses probabilistic reasoning to estimate the sentiment
# category of a review based on its extracted features.
#
# A fresh model is created to ensure that the evaluation
# is based on the current training data.
# ========================================

print("\nTraining Naive Bayes...")
classifier = nltk.NaiveBayesClassifier.train(training_set)


# ========================================
# MULTINOMIAL NAIVE BAYES
# ========================================
# Multinomial Naive Bayes is a probabilistic algorithm
# commonly used for text classification.
#
# It estimates the probability of each sentiment category
# based on the observed textual features.
# ========================================

print("Training Multinomial Naive Bayes...")
MNB_classifier = SklearnClassifier(MultinomialNB(), sparse=False)
MNB_classifier.train(training_set)


# ========================================
# BERNOULLI NAIVE BAYES
# ========================================
# Bernoulli Naive Bayes is designed for binary features.
#
# Since each word is represented as either present or absent,
# this algorithm is particularly relevant to the Boolean
# feature representation used in this project.
# ========================================

print("Training Bernoulli Naive Bayes...")
BernoulliNB_classifier = SklearnClassifier(BernoulliNB(), sparse=False)
BernoulliNB_classifier.train(training_set)


# ========================================
# LOGISTIC REGRESSION
# ========================================
# Logistic Regression is a supervised classification algorithm
# that estimates the probability of a review belonging
# to a particular sentiment category.
#
# It learns relationships between textual features
# and sentiment labels during the training process.
# ========================================

print("Training Logistic Regression...")
LogisticRegression_classifier = SklearnClassifier(LogisticRegression(), sparse=False)
LogisticRegression_classifier.train(training_set)


# ========================================
# SGD CLASSIFIER
# ========================================
# Stochastic Gradient Descent uses an iterative optimization
# process to train its classification model.
#
# It is particularly useful for high-dimensional problems,
# including text classification tasks involving large
# numbers of input features.
# ========================================

print("Training SGD...")
SGDClassifier_classifier = SklearnClassifier(SGDClassifier(), sparse=False)
SGDClassifier_classifier.train(training_set)


# ========================================
# SUPPORT VECTOR CLASSIFIER
# ========================================
# Support Vector Classification attempts to identify
# a decision boundary that separates the sentiment categories.
#
# Its kernel-based approach allows it to model more complex
# relationships between the input features.
# ========================================

print("Training SVC...")
SVC_classifier = SklearnClassifier(SVC(), sparse=False)
SVC_classifier.train(training_set)


# ========================================
# LINEAR SVC
# ========================================
# Linear Support Vector Classification uses a linear
# decision boundary to distinguish between sentiment categories.
#
# It is commonly applied to text classification because
# it can efficiently handle high-dimensional feature spaces.
# ========================================

print("Training Linear SVC...")
LinearSVC_classifier = SklearnClassifier(LinearSVC(), sparse=False)
LinearSVC_classifier.train(training_set)


# ========================================
# NU SVC
# ========================================
# NuSVC is another Support Vector Machine implementation.
#
# It uses the nu parameter to control aspects of the model,
# including the proportion of support vectors and training errors.
#
# This provides another SVM-based approach for comparison
# with the other classification algorithms.
# ========================================

print("Training NuSVC...")
NuSVC_classifier = SklearnClassifier(NuSVC(), sparse=False)
NuSVC_classifier.train(training_set)


# ========================================
# VOTING CLASSIFIER
# ========================================
# The ensemble model combines several trained classifiers
# using the majority voting strategy implemented earlier.
#
# Each included model independently predicts the sentiment
# of a review. The final prediction corresponds to the
# category receiving the highest number of votes.
#
# The objective is to combine different learning approaches
# and potentially obtain more reliable predictions than
# relying on a single classification algorithm.
# ========================================

print("\nCreating Voting Classifier...")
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
# MODEL EVALUATION FUNCTION
# ========================================
# This function evaluates a trained classifier using the
# testing dataset and compares its predictions with the
# actual sentiment labels.
#
# Several evaluation metrics are calculated:
#
# - Accuracy measures the overall proportion of correct predictions.
# - Balanced Accuracy considers the performance of both classes.
# - Precision measures the reliability of positive and negative predictions.
# - Recall measures how many actual examples of each category are detected.
# - F1-score combines precision and recall into a single metric.
#
# The confusion matrix provides additional information about
# correct and incorrect predictions.
#
# Finally, the results are returned in a dictionary to make
# comparisons between different models easier.
# ========================================

def evaluate_model(model, testing_set, model_name):

    y_true = [category for features, category in testing_set]
    y_pred = [model.classify(features) for features, category in testing_set]

    # Calculate evaluation metrics for both sentiment categories.
    accuracy = accuracy_score(y_true, y_pred)
    balanced_accuracy = balanced_accuracy_score(y_true, y_pred)

    precision_pos = precision_score(y_true, y_pred, pos_label="pos", zero_division=0)
    precision_neg = precision_score(y_true, y_pred, pos_label="neg", zero_division=0)

    recall_pos = recall_score(y_true, y_pred, pos_label="pos", zero_division=0)
    recall_neg = recall_score(y_true, y_pred, pos_label="neg", zero_division=0)

    f1_pos = f1_score(y_true, y_pred, pos_label="pos", zero_division=0)
    f1_neg = f1_score(y_true, y_pred, pos_label="neg", zero_division=0)

    # Examine the distribution of predicted categories and identify
    # how the model distributes its predictions between both classes.
    prediction_distribution = Counter(y_pred)

    # The confusion matrix summarizes correct and incorrect predictions.
    cm = confusion_matrix(y_true, y_pred, labels=["neg", "pos"])

    print("\n========================================")
    print("MODEL:", model_name)
    print("========================================")

    print("\nAccuracy:", round(accuracy * 100, 2), "%")
    print("Balanced Accuracy:", round(balanced_accuracy * 100, 2), "%")

    print("\nPositive reviews:")
    print("Precision POS:", round(precision_pos * 100, 2), "%")
    print("Recall POS:", round(recall_pos * 100, 2), "%")
    print("F1 POS:", round(f1_pos * 100, 2), "%")

    print("\nNegative reviews:")
    print("Precision NEG:", round(precision_neg * 100, 2), "%")
    print("Recall NEG:", round(recall_neg * 100, 2), "%")
    print("F1 NEG:", round(f1_neg * 100, 2), "%")

    print("\nPrediction distribution:")
    print(prediction_distribution)

    print("\nConfusion Matrix:")
    print("             Predicted")
    print("             NEG    POS")
    print("Actual NEG", cm[0])
    print("Actual POS", cm[1])

    print("\nDetailed classification report:")
    print(classification_report(y_true, y_pred, labels=["neg", "pos"], zero_division=0))

    # Return the evaluation results in a structured format
    # so that they can be stored and compared later.
    return {
        "Model": model_name,
        "Accuracy": accuracy * 100,
        "Balanced Accuracy": balanced_accuracy * 100,
        "Precision POS": precision_pos * 100,
        "Recall POS": recall_pos * 100,
        "F1 POS": f1_pos * 100,
        "Precision NEG": precision_neg * 100,
        "Recall NEG": recall_neg * 100,
        "F1 NEG": f1_neg * 100
    }


# ========================================
# EVALUATING ALL MODELS
# ========================================
# All trained classifiers are grouped into a single list
# to simplify the evaluation process.
#
# The same testing dataset is used for every model,
# ensuring that their results can be compared under
# identical conditions.
#
# The evaluation function is called for each classifier,
# and the results are stored for further analysis.
# ========================================

print("\n\n========================================")
print("EVALUATING ALL CLASSIFIERS")
print("========================================")

models = [

    (classifier, "Naive Bayes"),
    (MNB_classifier, "Multinomial Naive Bayes"),
    (BernoulliNB_classifier, "Bernoulli Naive Bayes"),
    (LogisticRegression_classifier, "Logistic Regression"),
    (SGDClassifier_classifier, "SGD"),
    (SVC_classifier, "SVC"),
    (LinearSVC_classifier, "Linear SVC"),
    (NuSVC_classifier, "NuSVC"),
    (voted_classifier, "Voting Classifier")
]

results = []

for model, name in models:

    result = evaluate_model(
        model,
        testing_set,
        name
    )

    results.append(result)


# ========================================
# DETECTING PREDICTION BIAS
# ========================================
# This section examines the distribution of positive and
# negative predictions produced by each classification model.
#
# The objective is to identify whether a model tends to predict
# one sentiment category significantly more often than the other.
#
# The difference between the two prediction percentages is used
# as a simple indicator of prediction imbalance.
#
# Thresholds are defined to identify moderate and strong
# prediction imbalances.
#
# However, this analysis does not represent a complete fairness
# evaluation. A balanced prediction distribution does not
# necessarily mean that a model is fair or accurate.
# Additional analysis of classification errors is required
# to obtain a more comprehensive understanding of model behavior.
# ========================================

print("\n\n========================================")
print("PREDICTION BIAS ANALYSIS")
print("========================================")

for model, name in models:

    predictions = [model.classify(features) for features, category in testing_set]
    distribution = Counter(predictions)

    total = len(predictions)

    positive_percentage = (distribution.get("pos", 0) / total) * 100
    negative_percentage = (distribution.get("neg", 0) / total) * 100

    print("\nModel:", name)
    print("Positive predictions:", round(positive_percentage, 2), "%")
    print("Negative predictions:", round(negative_percentage, 2), "%")

    difference = abs(positive_percentage - negative_percentage)
    print("Prediction imbalance:", round(difference, 2), "%")

    if difference >= 40:
        print("WARNING: Strong prediction imbalance detected!")

    elif difference >= 20:
        print("WARNING: Moderate prediction imbalance detected!")

    else:
        print("Prediction distribution is relatively balanced.")


# ========================================
# MOST INFORMATIVE FEATURES
# ========================================
# This section identifies the words that provide the strongest
# information for distinguishing between positive and negative reviews.
#
# The Naive Bayes classifier estimates how informative individual
# features are when determining the sentiment category.
#
# Displaying the 15 most informative features helps us understand
# which words have the greatest influence on the model's predictions.
#
# It also provides a more interpretable view of the relationship
# between vocabulary and sentiment classification.
# ========================================

print("\n\n========================================")
print("MOST INFORMATIVE FEATURES")
print("========================================")

classifier.show_most_informative_features(15)


# ========================================
# TESTING VOTING CONFIDENCE
# ========================================
# The final section examines the confidence of the Voting Classifier
# by comparing the predictions made by its individual models.
#
# For each selected review, the ensemble prediction is displayed
# alongside the actual sentiment category.
#
# The confidence score represents the proportion of classifiers
# that agree with the majority prediction.
#
# This makes it possible to identify cases where the models
# strongly agree and cases where their predictions are divided.
#
# A high agreement score should not automatically be interpreted
# as a high probability that the prediction is correct.
# ========================================

print("\n\n========================================")
print("VOTING CLASSIFIER CONFIDENCE")
print("========================================")

for i in range(min(10, len(testing_set))):

    features, actual_category = testing_set[i]
    prediction = voted_classifier.classify(features)
    confidence = voted_classifier.confidence(features)

    print("\nActual:", actual_category)
    print("Predicted:", prediction)
    print("Confidence:", round(confidence * 100, 2), "%")

print("\nAnalysis completed!")
