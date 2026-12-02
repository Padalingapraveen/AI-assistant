

"""Explainable activity recommendation engine."""

from dataclasses import dataclass
from datetime import datetime

from config.ai_rules import (
    ACTIVITY_RULES,
    PREFERENCE_RECOMMENDATIONS,
)

from features.greetings import get_greeting_period
from features.content import get_favorite_category


@dataclass(frozen=True)
class RecommendationResult:

    activity: str
    category: str
    explanation: str
    suggested_command: str | None = None


def recommend_activity(
    current_time: datetime | None = None,
) -> RecommendationResult:
    """Recommend an activity using local time."""

    now = (
        datetime.now()
        if current_time is None
        else current_time
    )

    if not isinstance(now, datetime):
        raise ValueError(
            "Current time must be a datetime object."
        )

    hour = now.hour

    period = get_greeting_period(hour)

    rule = ACTIVITY_RULES[period]

    return RecommendationResult(
        activity=rule["activity"],

        category=period,

        explanation=(
            f"Input feature: Current hour = {hour}\n"
            f"Matched rule: {period.title()}\n"
            f"Reason: {rule['reason']}\n"
            "Method: Rule-based recommendation."
        ),
    )


def recommend_personalized(
    content_usage: dict[str, int],
    current_time: datetime | None = None,
) -> RecommendationResult:
    """Recommend content using observed preferences."""

    favorite = get_favorite_category(content_usage)

    if favorite not in PREFERENCE_RECOMMENDATIONS:

        fallback = recommend_activity(current_time)

        return RecommendationResult(
            activity=fallback.activity,

            category=fallback.category,

            explanation=(
                "No unique entertainment preference "
                "has been established.\n"
                "Using time-based recommendation.\n"
                f"{fallback.explanation}"
            ),
        )

    rule = PREFERENCE_RECOMMENDATIONS[favorite]

    return RecommendationResult(
        activity=rule["activity"],

        category=favorite,

        suggested_command=rule["command"],

        explanation=(
            f"Observed content usage: {content_usage}\n"
            f"Most requested category: {favorite}\n"
            f"Category frequency: "
            f"{content_usage[favorite]}\n"
            "Method: Frequency-based personalization."
        ),
    )
