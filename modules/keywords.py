import spacy
from collections import Counter


def _load_nlp():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        from spacy.cli import download

        download("en_core_web_sm")
        return spacy.load("en_core_web_sm")


def extract_keywords(text, num_keywords=10):
    nlp = _load_nlp()
    doc = nlp(text)

    words = [
        token.text.lower()
        for token in doc
        if token.is_alpha and not token.is_stop
    ]

    freq = Counter(words)
    return freq.most_common(num_keywords)
