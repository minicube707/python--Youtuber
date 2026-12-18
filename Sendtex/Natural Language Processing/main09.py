from nltk.corpus import wordnet

# ========================================
# WORDNET
# ========================================
# WordNet is a lexical database included in NLTK that organizes English words into groups of
# cognitive synonyms called synsets (synonym sets). Each synset represents a specific meaning of
# a word and contains information such as its definition, examples, and relationships with other words.
# WordNet is particularly useful in Natural Language Processing (NLP) because it helps computers
# understand the relationships between words and their meanings. Unlike a traditional dictionary,
# WordNet connects words through semantic relationships such as synonyms, antonyms, hypernyms, and hyponyms.
# ========================================

# Find all synsets (sets of synonyms) associated with the word "program"
syns = wordnet.synsets("program")
print("Set of synonyms of program:\n", syns)

# Display the name of the first synset
print("\nFirst element of the set:\n", syns[0].name())

# Display the first lemma (word) of the first synset
print("\nFirst lemma of the first synset:\n", syns[0].lemmas()[0].name())

# Display the definition of the first synset
print("\nFirst definition of the first synset:\n", syns[0].definition())

# Display examples of how the word is used
print("\nSomes exemples:\n", syns[0].examples())

# Create two empty lists to store synonyms and antonyms
synonyms = []
antonyms = []

print("\nDisplay each lemma of each synonyms:")

# Retrieve all synsets associated with the word "good"
for syn in wordnet.synsets("good"):
    for l in syn.lemmas():

        print("l:", l)
        synonyms.append(l.name())

        # Check whether the lemma has any antonyms
        if l.antonyms():
            antonyms.append(l.antonyms()[0].name())

# Display unique synonyms and antonyms using sets
print("\nSysnonyms:\n", set(synonyms))
print("\nAntonyms:\n", set(antonyms))


# =================================
#           Example 1
# =================================

# Compare the semantic similarity between "ship" and "boat"
# using the Wu-Palmer similarity measure
w1 = wordnet.synset('ship.n.01')
w2 = wordnet.synset('boat.n.01')
print("\nSimilarity between ship and boat: ", w1.wup_similarity(w2))


# =================================
#           Example 2
# =================================

# Compare the semantic similarity between "ship" and "car"
w1 = wordnet.synset('ship.n.01')
w2 = wordnet.synset('car.n.01')
print("\nSimilarity between ship and car: ", w1.wup_similarity(w2))


# =================================
#           Example 3
# =================================

# Compare the semantic similarity between "ship" and "cat"
w1 = wordnet.synset('ship.n.01')
w2 = wordnet.synset('cat.n.01')
print("\nSimilarity between ship and cat: ", w1.wup_similarity(w2))