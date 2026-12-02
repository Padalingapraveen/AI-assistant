"""Manage temporary user session information."""

from dataclasses import dataclass, field
from datetime import datetime

from config.settings import (
    DEFAULT_USER_NAME,
    MAX_HISTORY_SIZE,
)


@dataclass
class Session:
    """Store assistant state for the current session."""

    user_name: str = DEFAULT_USER_NAME

    started_at: datetime = field(
        default_factory=datetime.now
    )

    previous_command: str = ""
    previous_intent: str = ""

    last_explanation: str = ""

    last_intent_score: int = 0

    last_matching_method: str = ""

    last_calculation_result: float | None = None

    pending_intent: str | None = None

    command_count: int = 0

    is_active: bool = True

    history: list[dict[str, str]] = field(
        default_factory=list
    )

    preferences: dict[str, str] = field(
        default_factory=dict
    )

    intent_usage: dict[str, int] = field(
        default_factory=dict
    )

    def record_command(
        self,
        command: str,
        intent: str
    ) -> None:
        """Record a processed command and its intent."""

        self.previous_command = command
        self.previous_intent = intent

        self.command_count += 1

        self.history.append({
            "command": command,
            "intent": intent,
        })

        if len(self.history) > MAX_HISTORY_SIZE:
            self.history.pop(0)

        self.intent_usage[intent] = (
            self.intent_usage.get(intent, 0) + 1
        )

    def set_preference(
        self,
        key: str,
        value: str
    ) -> None:
        """Store a temporary user preference."""

        self.preferences[key] = value

    def get_preference(
        self,
        key: str,
        default: str = ""
    ) -> str:
        """Retrieve a temporary user preference."""

        return self.preferences.get(key, default)

    def get_duration(self) -> float:
        """Return session duration in seconds."""

        return (
            datetime.now() - self.started_at
        ).total_seconds()


    def record_decision(
        self,
        score: int,
        method: str,
        explanation: str
    ) -> None:
        """Store the most recent recognition decision."""

        self.last_intent_score = score
        self.last_matching_method = method
        self.last_explanation = explanation
        
    def end_session(self) -> None:
        """Mark the current session as inactive."""

        self.is_active = False