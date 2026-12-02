
"""Knowledge base for rule-based AI demonstrations."""

ACTIVITY_RULES = {
    "morning": {
        "activity": (
            "Plan your day, exercise or study "
            "an important topic."
        ),
        "reason": (
            "Morning is a suitable period for "
            "planning and focused activities."
        ),
    },

    "afternoon": {
        "activity": (
            "Take a short break and review "
            "your remaining tasks."
        ),
        "reason": (
            "Afternoon is a suitable period for "
            "reviewing progress and managing tasks."
        ),
    },

    "evening": {
        "activity": (
            "Review what you learned today "
            "or practice a new skill."
        ),
        "reason": (
            "Evening can be used for reflection "
            "and personal development."
        ),
    },

    "night": {
        "activity": (
            "Relax, prepare for tomorrow "
            "and get sufficient rest."
        ),
        "reason": (
            "Night is generally a suitable "
            "period for rest and recovery."
        ),
    },
}


SENTIMENT_WEIGHTS = {
    # Positive features
    "love": 2,
    "happy": 2,
    "excellent": 3,
    "amazing": 3,
    "great": 2,
    "good": 1,
    "enjoy": 2,
    "excited": 2,
    "wonderful": 3,
    "success": 2,
    "hopeful": 2,
    "confident": 2,
    "awesome": 3,
    "helpful": 1,
    "positive": 2,

    # Negative features
    "hate": -3,
    "sad": -2,
    "bad": -1,
    "terrible": -3,
    "awful": -3,
    "angry": -2,
    "tired": -1,
    "worried": -2,
    "failure": -2,
    "unhappy": -2,
    "frustrated": -2,
    "disappointed": -2,
    "negative": -2,
    "boring": -1,
    "horrible": -3,
}


PREFERENCE_RECOMMENDATIONS = {
    "quote": {
        "activity": (
            "Read a motivational quote and "
            "set a small achievable goal."
        ),
        "command": "quote",
    },

    "joke": {
        "activity": (
            "Take a short entertainment break "
            "with a joke."
        ),
        "command": "joke",
    },

    "fact": {
        "activity": (
            "Explore an interesting fact "
            "and learn something new."
        ),
        "command": "fact",
    },
}
