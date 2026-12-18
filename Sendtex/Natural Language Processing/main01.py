from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# ========================================
# STOP WORDS
# ========================================
# Stop words are common words that usually carry little meaningful information in a text, such as "the", "is", "and", or "to".
# In Natural Language Processing (NLP), removing stop words helps reduce unnecessary data and focus on the most important words.
# This process is called stop word removal and is commonly used during text preprocessing to improve text analysis.
# ========================================


# Sample sentence
example_sent = "This is a sample sentence, showing off the stop words filtration."

# Load English stop words
stop_words = set(stopwords.words('english'))

print("Stop Words: ")
print(stop_words)


# =================================
#           Method 1
# =================================
words = word_tokenize(example_sent)

filtered_sentence = []

for w in words:
    if w not in stop_words:
        filtered_sentence.append(w)

print("\nFiltered Sentence: ")
print(filtered_sentence)


# =================================
#           Method 2
# =================================
filtered_sentence = []
filtered_sentence = [w for w in words if not w in stop_words]

print("\nFiltered Sentence: ")
print(filtered_sentence)