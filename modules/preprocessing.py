import re
import unicodedata

URL_PATTERN = re.compile(r"https?://\S+|www\.\S+")
HTML_TAG_PATTERN = re.compile(r"<.*?>")
MULTISPACE_PATTERN = re.compile(r"\s+")


def normalize_unicode(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def remove_urls(text: str) -> str:
    return URL_PATTERN.sub("", text)


def remove_html(text: str) -> str:
    return HTML_TAG_PATTERN.sub(" ", text)


def basic_clean(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = normalize_unicode(text)
    text = remove_html(text)
    text = remove_urls(text)
    text = text.strip()
    text = MULTISPACE_PATTERN.sub(" ", text)
    return text


def preprocess_text(text: str) -> str:
    """Pipeline for preparing text for model"""
    text = basic_clean(text)
    return text.lower()
