
"""Explainable weighted text classification."""

from dataclasses import dataclass

from config.ai_rules import SENTIMENT_WEIGHTS

from config.settings import (
    MAX_CLASSIFICATION_LENGTH,
    POSITIVE_CLASSIFICATION_THRESHOLD,
    NEGATIVE_CLASSIFICATION_THRESHOLD,
)

from core.normalizer import tokenize


@dataclass(frozen=True)
class ClassificationResult:

    label: str
    score: int
    tokens: tuple[str, ...]
    positive_features: tuple[str, ...]
    negative_features: tuple[str, ...]
    feature_weights: tuple[tuple[str, int], ...]
    explanation: str


def extract_features(text: str) -> list[str]:
    """Validate and tokenize the supplied text."""

    if not isinstance(text, str):
        raise ValueError("Text must be a string.")

    text = text.strip()

    if not text:
        raise ValueError(
            "Enter some text to classify."
        )

    if len(text) > MAX_CLASSIFICATION_LENGTH:
        raise ValueError(
            "Classification text is too long."
        )

    if not text.isprintable():
        raise ValueError(
            "Text contains invalid characters."
        )

    tokens = tokenize(text)

    if not tokens:
        raise ValueError(
            "No meaningful words were found."
        )

    return tokens


def classify_score(score: int) -> str:
    """Convert a weighted score into a label."""

    if score >= POSITIVE_CLASSIFICATION_THRESHOLD:
        return "positive"

    if score <= NEGATIVE_CLASSIFICATION_THRESHOLD:
        return "negative"

    return "neutral"


def classify_text(text: str) -> ClassificationResult:
    """Classify text using manually assigned weights."""

    tokens = extract_features(text)

    positive = []

    negative = []

    matched_features = []

    score = 0

    for token in tokens:

        weight = SENTIMENT_WEIGHTS.get(token, 0)

        if weight == 0:
            continue

        matched_features.append((token, weight))

        score += weight

        if weight > 0:
            positive.append(token)

        else:
            negative.append(token)

    label = classify_score(score)

    contributions = ", ".join(
        f"{word}({weight:+d})"
        for word, weight in matched_features
    )

    explanation = (
        f"Extracted tokens: {len(tokens)}\n"
        f"Positive features: "
        f"{', '.join(positive) or 'None'}\n"
        f"Negative features: "
        f"{', '.join(negative) or 'None'}\n"
        f"Weighted contributions: "
        f"{contributions or 'None'}\n"
        f"Total weighted score: {score:+d}\n"
        f"Classification: {label.upper()}\n"
        "Method: Manually weighted rule-based classifier."
    )

    return ClassificationResult(
        label=label,
        score=score,
        tokens=tuple(tokens),
        positive_features=tuple(positive),
        negative_features=tuple(negative),
        feature_weights=tuple(matched_features),
        explanation=explanation,
    )
