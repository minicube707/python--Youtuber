import kagglehub
import pandas as pd
import os

import sentiment_mod as s

# ========================================
# TWITTER SENTIMENT
# ========================================

# Download the dataset if it is not already available
if not os.path.exists("./datasets"):

    # Download the Twitter sentiment dataset from Kaggle
    # https://www.kaggle.com/datasets/saurabhshahane/twitter-sentiment-dataset
    path = kagglehub.dataset_download("saurabhshahane/twitter-sentiment-dataset", output_dir="./datasets")
    print("Path to dataset files:", path)


# Load and display the dataset
df = pd.read_csv('datasets/Twitter_Data.csv')
print(df.head())


# Remove neutral tweets from the dataset
df = df[df["category"] != 0].reset_index(drop=True)
print(df["category"].value_counts())
print("")


# Analyze a maximum of 1,000 tweets
max_iterations = 1_000

for index, row in df.iterrows():

    if index >= max_iterations:
        break

    tweet = row["clean_text"]

    # Predict the sentiment and calculate the confidence score
    sentiment_value, confidence = s.sentiment(tweet)

    print(tweet, sentiment_value, confidence)

    # Save predictions with a confidence score of at least 80%
    if confidence * 100 >= 80:
        with open("twitter-out.txt", "a", encoding="utf-8") as output:
            output.write(str(sentiment_value) + "\n")
