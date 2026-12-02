
"""Educational explanations of AI and ML concepts."""


AI_CONCEPTS = {
    "artificial intelligence": (
        "Artificial Intelligence is the field of "
        "building systems that perform tasks "
        "associated with human intelligence. "
        "NEXORA uses rule-based AI."
    ),

    "machine learning": (
        "Machine Learning involves learning patterns "
        "from data. NEXORA demonstrates related "
        "concepts without training an ML model."
    ),

    "feature extraction": (
        "Feature extraction converts raw input "
        "into meaningful representations. "
        "NEXORA extracts words, time periods "
        "and numerical activity ratings."
    ),

    "classification": (
        "Classification assigns an input to a "
        "category. NEXORA uses manually weighted "
        "words to classify text as positive, "
        "negative or neutral."
    ),

    "weighted scoring": (
        "Weighted scoring assigns different "
        "importance values to input features. "
        "The combined score determines a result."
    ),

    "decision tree": (
        "A decision tree evaluates conditions "
        "from a root node through internal nodes "
        "until a leaf decision is reached."
    ),

    "recommendation": (
        "Recommendation systems suggest relevant "
        "items or activities. NEXORA uses time "
        "rules and observed content preferences."
    ),

    "explainable ai": (
        "Explainable AI provides understandable "
        "reasons for system decisions. NEXORA "
        "exposes matching rules, feature weights "
        "and decision paths."
    ),

    "deep learning": (
        "Deep Learning uses neural networks "
        "with multiple layers. NEXORA's upcoming "
        "perceptron laboratory demonstrates "
        "foundational neural computation."
    ),
}


def list_ai_concepts() -> str:
    """Display the available educational concepts."""

    lines = [
        "AI AND ML LEARNING LAB",
        "------------------------------",
    ]

    for concept in AI_CONCEPTS:

        lines.append(
            f"  learn {concept}"
        )

    lines.append(
        "\nExample: learn feature extraction"
    )

    return "\n".join(lines)


def explain_concept(concept: str) -> str:
    """Explain a supported AI concept."""

    if not isinstance(concept, str):
        raise ValueError(
            "Concept must be a string."
        )

    normalized = concept.strip().casefold()

    aliases = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "dl": "deep learning",
        "xai": "explainable ai",
    }

    normalized = aliases.get(
        normalized, normalized
    )

    if normalized not in AI_CONCEPTS:
        raise ValueError(
            "Unknown concept. "
            "Type 'ai concepts' for available topics."
        )

    return (
        f"{normalized.title()}\n"
        f"{AI_CONCEPTS[normalized]}"
    )
