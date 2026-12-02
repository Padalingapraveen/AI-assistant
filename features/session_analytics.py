"""Temporary session analytics for NEXORA AI."""

from core.session import Session


def get_most_used_intent(
    session: Session,
) -> str | None:
    """Return the most frequently used intent."""

    excluded = {
        "unknown",
        "ambiguous",
        "invalid",
        "clarification",
        "confirmation",
        "session_stats",
        "negation",
        "context_reset",
    }

    usage = {
        intent: count
        for intent, count in session.intent_usage.items()
        if intent not in excluded and count > 0
    }

    if not usage:
        return None

    highest = max(usage.values())

    favorites = [
        intent
        for intent, count in usage.items()
        if count == highest
    ]

    if len(favorites) != 1:
        return None

    return favorites[0]


def get_context_usage_rate(
    session: Session,
) -> float:
    """Calculate the contextual processing percentage."""

    if session.command_count == 0:
        return 0.0

    return (
        session.contextual_command_count
        / session.command_count
        * 100
    )


def format_duration(seconds: float) -> str:
    """Convert seconds into readable session duration."""

    total = max(0, int(seconds))

    hours, remaining = divmod(total, 3600)

    minutes, seconds = divmod(remaining, 60)

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def get_session_metrics(
    session: Session,
) -> dict:
    """Collect current session metrics."""

    return {
        "user_name": session.user_name,

        "duration": format_duration(
            session.get_duration()
        ),

        "total_commands": session.command_count,

        "contextual_commands": (
            session.contextual_command_count
        ),

        "context_usage_rate": (
            get_context_usage_rate(session)
        ),

        "clarifications": session.clarification_count,

        "confirmed_suggestions": (
            session.confirmed_suggestions
        ),

        "rejected_suggestions": (
            session.rejected_suggestions
        ),

        "resolved_ambiguities": (
            session.resolved_ambiguities
        ),

        "most_used_intent": (
            get_most_used_intent(session)
        ),

        "favorite_content": session.get_preference(
            "favorite_content",
            "Not determined",
        ),

        "games_played": session.game_stats.games_played,

        "games_won": session.game_stats.games_won,
    }


def build_session_report(
    session: Session,
) -> str:
    """Generate a human-readable session report."""

    metrics = get_session_metrics(session)

    return (
        f"SESSION ANALYTICS\n"
        f"------------------------------\n"
        f"User: {metrics['user_name']}\n"
        f"Duration: {metrics['duration']}\n"
        f"Total commands: {metrics['total_commands']}\n"
        f"Contextual commands: "
        f"{metrics['contextual_commands']}\n"
        f"Context usage rate: "
        f"{metrics['context_usage_rate']:.1f}%\n"
        f"Clarifications: {metrics['clarifications']}\n"
        f"Confirmed suggestions: "
        f"{metrics['confirmed_suggestions']}\n"
        f"Rejected suggestions: "
        f"{metrics['rejected_suggestions']}\n"
        f"Resolved ambiguities: "
        f"{metrics['resolved_ambiguities']}\n"
        f"Most used intent: "
        f"{metrics['most_used_intent'] or 'Not determined'}\n"
        f"Favorite content: "
        f"{metrics['favorite_content']}\n"
        f"Games played: {metrics['games_played']}\n"
        f"Games won: {metrics['games_won']}"
    )