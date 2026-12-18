from nltk.stem import WordNetLemmatizer

# ========================================
# LEMMATIZING
# ========================================
# Lemmatization is a technique used in Natural Language Processing (NLP) to reduce words to their base or dictionary form,
# called a lemma. Unlike stemming, which simply removes word endings, lemmatization takes into account the meaning and
# grammatical context of a word. For example, words like "running", "ran" and "runs" can all be reduced to "run".
# This technique helps simplify text, reduce the number of different word forms and improve text analysis.
# ========================================

lemmatizer = WordNetLemmatizer()

print(lemmatizer.lemmatize("cats"))
print(lemmatizer.lemmatize("cacti"))
print(lemmatizer.lemmatize("geese"))
print(lemmatizer.lemmatize("rocks"))
print(lemmatizer.lemmatize("python"))
print(lemmatizer.lemmatize("better", pos="a"))
print(lemmatizer.lemmatize("best", pos="a"))
print(lemmatizer.lemmatize("run"))
print(lemmatizer.lemmatize("run",'v'))