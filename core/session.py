"""Manage temporary user session information."""

from dataclasses import dataclass, field
from datetime import datetime
from features.game import GameState, GameStats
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

    # Contextual intelligence memory

    last_content_category: str | None = None

    pending_suggestion: str | None = None

    pending_candidates: list[str] = field(
        default_factory=list
    )

    pending_original_command: str | None = None

    contextual_command_count: int = 0

    clarification_count: int = 0

    confirmed_suggestions: int = 0

    rejected_suggestions: int = 0

    resolved_ambiguities: int = 0
     
    def set_pending_suggestion(
        self,
        suggestion: str,
    ) -> None:
        """Store a command awaiting user confirmation."""

        self.clear_pending_context()

        self.pending_suggestion = suggestion

        self.clarification_count += 1

    def set_pending_ambiguity(
        self,
        candidates: list[str],
        original_command: str,
    ) -> None:
        """Store competing intents awaiting clarification."""

        self.clear_pending_context()

        self.pending_candidates = list(candidates)

        self.pending_original_command = original_command

        self.clarification_count += 1

    def clear_pending_context(self) -> None:
        """Remove unresolved conversational actions."""

        self.pending_intent = None

        self.pending_suggestion = None

        self.pending_candidates.clear()

        self.pending_original_command = None

    def has_pending_context(self) -> bool:
        """Check whether clarification is required."""

        return bool(
            self.pending_suggestion
            or self.pending_candidates
        )

    def record_contextual_command(self) -> None:
        """Track context-aware command execution."""

        self.contextual_command_count += 1

    def clear_conversation_context(self) -> None:
        """Reset conversational references."""

        self.clear_pending_context()

        self.last_calculation_result = None

        self.last_content_category = None

        self.previous_command = ""

        self.previous_intent = ""

        self.last_explanation = ""

        self.last_intent_score = 0

        self.last_matching_method = ""


    previous_command: str = ""
    previous_intent: str = ""

    last_explanation: str = ""

    last_intent_score: int = 0

    last_matching_method: str = ""

    last_calculation_result: float | None = None

    pending_intent: str | None = None

    command_count: int = 0

    is_active: bool = True

        # Entertainment session state
    content_bags: dict[str, list[str]] = field(
        default_factory=dict
    )

    last_content: dict[str, str] = field(
        default_factory=dict
    )

    content_usage: dict[str, int] = field(
        default_factory=dict
    )

    # Interactive game state
    active_game: GameState | None = None

    game_stats: GameStats = field(
        default_factory=GameStats
    )

    history: list[dict[str, str]] = field(
        default_factory=list
    )

    preferences: dict[str, str] = field(
        default_factory=dict
    )

    intent_usage: dict[str, int] = field(
        default_factory=dict
    )
    def record_content_usage(
        self,
        category: str
    ) -> None:
        """Track successful entertainment requests."""

        self.content_usage[category] = (
            self.content_usage.get(category, 0) + 1
        )

    def has_active_game(self) -> bool:
        """Check whether a game is currently running."""

        return (
            self.active_game is not None
            and self.active_game.status == "active"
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