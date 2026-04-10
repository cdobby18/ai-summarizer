import spacy
from collections import Counter

nlp = spacy.load("en_core_web_sm")

def extract_keywords(text, num_keywords=10):

    doc = nlp(text)

    words = [
        token.text.lower()
        for token in doc
        if token.is_alpha and not token.is_stop
    ]

    freq = Counter(words)

    keywords = freq.most_common(num_keywords)

    return keywords