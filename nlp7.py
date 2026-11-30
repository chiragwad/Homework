import re
import math
from collections import Counter

import numpy as np
from sklearn.naive_bayes import MultinomialNB

# Training data and labels from the assignment
documents = [
    "The team won the cricket match",
    "The player scored a goal in the match",
    "The coach trained the team for the tournament",
    "The computer uses a fast processor",
    "New software improves computer performance",
    "The processor supports advanced software",
]
labels = ["Sports", "Sports", "Sports", "Technology", "Technology", "Technology"]

# Lowercase tokenization; retain all words, including stop words.
def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())

tokenized_docs = [tokenize(doc) for doc in documents]

# Build a sorted vocabulary and document frequencies.
vocabulary = sorted({term for doc in tokenized_docs for term in doc})
N = len(tokenized_docs)
df = {
    term: sum(term in set(doc) for doc in tokenized_docs)
    for term in vocabulary
}
idf = {term: math.log(N / df[term]) for term in vocabulary}

# Create one normalized-TF-IDF vector in the fixed vocabulary order.
def tfidf_vector(tokens):
    counts = Counter(tokens)
    doc_length = len(tokens)
    if doc_length == 0:
        raise ValueError("Cannot vectorize an empty document.")
    return np.array([
        (counts.get(term, 0) / doc_length) * idf[term]
        for term in vocabulary
    ], dtype=float)

X_train = np.vstack([tfidf_vector(doc) for doc in tokenized_docs])

print("Vocabulary (index: term):")
for i, term in enumerate(vocabulary):
    print(f"{i}: {term} (DF={df[term]}, IDF={idf[term]:.4f})")

print()
print("Training TF-IDF matrix (rows D1-D6, columns in vocabulary order):")
np.set_printoptions(precision=4, suppress=True, linewidth=180)
print(X_train)

# Train the predefined Multinomial Naive Bayes classifier.
model = MultinomialNB(alpha=1.0)
model.fit(X_train, labels)

# Transform test sentences with the SAME vocabulary and IDF values.
test_sentences = [
    "The team won the tournament",
    "The computer has advanced software",
]
test_tokens = [tokenize(sentence) for sentence in test_sentences]
X_test = np.vstack([tfidf_vector(doc) for doc in test_tokens])

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)

print()
print("Test TF-IDF matrix (rows T1-T2):")
print(X_test)
print()
print("Classification results:")
for i, (prediction, probability) in enumerate(zip(predictions, probabilities), start=1):
    print(
        f"T{i}: {prediction} | "
        f"P(Sports)={probability[list(model.classes_).index('Sports')]:.4f}, "
        f"P(Technology)={probability[list(model.classes_).index('Technology')]:.4f}"
    )
