"""Generate personalized and time-aware greetings."""

from datetime import datetime

from config.settings import (
    MORNING_START_HOUR,
    AFTERNOON_START_HOUR,
    EVENING_START_HOUR,
    NIGHT_START_HOUR,
)


def get_greeting_period(hour: int) -> str:
    """Classify an hour into a greeting period."""

    if type(hour) is not int or not 0 <= hour <= 23:
        raise ValueError("Hour must be an integer from 0 to 23.")

    if MORNING_START_HOUR <= hour < AFTERNOON_START_HOUR:
        return "morning"

    if AFTERNOON_START_HOUR <= hour < EVENING_START_HOUR:
        return "afternoon"

    if EVENING_START_HOUR <= hour < NIGHT_START_HOUR:
        return "evening"

    return "night"


def build_greeting(
    user_name: str,
    current_time: datetime | None = None
) -> str:
    """Generate a personalized greeting."""

    now = current_time if current_time is not None else datetime.now()

    period = get_greeting_period(now.hour)

    if period == "night":
        return (
            f"Hello, {user_name}! "
            "Hope your night is going well."
        )

    return (
        f"Good {period}, {user_name}! "
        "How can I assist you today?"
    )


def build_welcome(user_name: str) -> str:
    """Generate the initial personalized welcome."""

    return (
        f"{build_greeting(user_name)}\n"
        f"Welcome to your NEXORA AI workspace."
    )


def build_farewell(user_name: str) -> str:
    """Generate a personalized farewell."""

    return (
        f"Goodbye, {user_name}! "
        "Thank you for using NEXORA AI."
    )