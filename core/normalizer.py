"""Normalize user input for intent recognition."""

import re
import unicodedata


def normalize_text(text: str) -> str:
    """Standardize user text without removing math operators."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Normalize compatible Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Normalize letter case
    text = text.casefold()

    # Standardize mathematical symbols
    text = text.replace("×", "*")
    text = text.replace("÷", "/")
    text = text.replace("−", "-")

    # Remove surrounding whitespace
    text = text.strip()

    # Replace repeated whitespace with a single space
    text = re.sub(r"\s+", " ", text)

    # Remove trailing conversational punctuation
    text = text.rstrip("?!").rstrip()

    return text


def tokenize(text: str) -> list[str]:
    """Extract individual word tokens from normalized text."""

    normalized = normalize_text(text)

    return re.findall(r"\b\w+\b", normalized)