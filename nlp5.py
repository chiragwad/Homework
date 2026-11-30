import re
import nltk
import spacy

from nltk.corpus import stopwords, wordnet
from nltk.stem import PorterStemmer, SnowballStemmer, LancasterStemmer
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag

# Download NLTK data
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")
nltk.download("averaged_perceptron_tagger_eng")

# Sample text
text = """The researchers were studying different natural language
processing techniques. They analyzed the texts, comparing various
methods for processing, understanding, and classifying documents.
The studies showed that the models performed better when the data
was cleaned and normalized."""

# Convert to lowercase
text = text.lower()

# Tokenize the text
tokens = re.findall(r'\b[a-z]+\b', text)

# Remove stopwords
stop_words = set(stopwords.words("english"))
tokens = [word for word in tokens if word not in stop_words]

print("Tokens:")
print(tokens)

# Initialize stemmers and lemmatizer
porter = PorterStemmer()
snowball = SnowballStemmer("english")
lancaster = LancasterStemmer()
wordnet_lemmatizer = WordNetLemmatizer()

# Get the correct POS tag for WordNet
def get_wordnet_pos(word):
    tag = pos_tag([word])[0][1]

    if tag.startswith("J"):
        return wordnet.ADJ
    elif tag.startswith("V"):
        return wordnet.VERB
    elif tag.startswith("N"):
        return wordnet.NOUN
    elif tag.startswith("R"):
        return wordnet.ADV
    else:
        return wordnet.NOUN


# Words given in the question
words = [
    "researchers",
    "studying",
    "analyzed",
    "texts",
    "comparing",
    "methods",
    "processing",
    "understanding",
    "documents"
]

# Load spaCy model
nlp = spacy.load("en_core_web_sm")
doc = nlp(" ".join(words))

# Store spaCy lemmas
spacy_lemmas = {}

for token in doc:
    spacy_lemmas[token.text] = token.lemma_

# Display results
print("\nResults:")
print(f"{'Word':15}{'Porter':15}{'Snowball':15}{'Lancaster':15}"
      f"{'WordNet':15}{'spaCy':15}")

for word in words:
    wordnet_lemma = wordnet_lemmatizer.lemmatize(
        word,
        get_wordnet_pos(word)
    )

    print(
        f"{word:15}"
        f"{porter.stem(word):15}"
        f"{snowball.stem(word):15}"
        f"{lancaster.stem(word):15}"
        f"{wordnet_lemma:15}"
        f"{spacy_lemmas[word]:15}"
    )