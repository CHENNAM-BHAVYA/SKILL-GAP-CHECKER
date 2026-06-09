import re


def normalize_text(text):
    return re.sub(r"[^A-Za-z0-9+/., ]+", " ", text).lower()


def extract_keywords(text, keywords):
    normalized = normalize_text(text)
    found = set()
    for keyword in keywords:
        pattern = r"\b" + re.escape(keyword.lower()) + r"\b"
        if re.search(pattern, normalized):
            found.add(keyword)
    return sorted(found)
