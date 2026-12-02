"""Main assistant controller for NEXORA AI."""

from config.settings import (
    APP_NAME,
    CONTEXT_MATCH_SCORE,
    GAME_CANCEL_COMMANDS,
    GAME_RESTART_COMMANDS,
)

from core.session import Session
from core.response import Response
from core.intent_engine import detect_intent
from core.normalizer import normalize_text

from core.router import (
    route_command,
    handle_game_guess,
    handle_game_cancel,
    handle_game_restart,
)

from core.context_engine import (
    process_context,
    prepare_clarification,
    is_negated_command,
)

from utils.validators import (
    validate_name,
    validate_command,
)

from utils.console import (
    display_banner,
    display_message,
    display_response,
    display_error,
    read_input,
)

from features.greetings import build_welcome


def initialize_session() -> Session:
    """Initialize a personalized assistant session."""

    display_banner()

    display_message("Hello! Welcome to NEXORA AI.")

    while True:

        try:

            raw_name = read_input(
                f"{APP_NAME}: What is your name? "
            )

            user_name = validate_name(raw_name)

            break

        except ValueError as error:

            display_error(str(error))

    session = Session(user_name=user_name)

    display_message(
        build_welcome(session.user_name)
    )

    display_message(
        "Type 'help' to see available commands."
    )

    return session


def process_game_context(
    command: str,
    session: Session,
) -> Response | None:
    """Handle commands associated with an active game."""

    normalized = normalize_text(command)

    # A pending clarification takes priority over
    # cancellation when there is no active game.
    if not session.has_active_game():

        if session.has_pending_context():
            return None

        if normalized in GAME_CANCEL_COMMANDS:
            return handle_game_cancel(session)

        if normalized in GAME_RESTART_COMMANDS:
            return handle_game_restart(session)

        return None

    if normalized in GAME_CANCEL_COMMANDS:

        return handle_game_cancel(session)

    if normalized in GAME_RESTART_COMMANDS:

        return handle_game_restart(session)

    result = detect_intent(normalized)

    allowed_intents = {
        "exit",
        "help",
        "explain",
        "game_stats",
        "game",
        "about",
        "version",
        "diagnostics",
    }

    if result.intent in allowed_intents:
        return None

    return handle_game_guess(
        normalized,
        session,
    )


def record_response(
    command: str,
    response: Response,
    session: Session,
    contextual: bool = False,
) -> Response:
    """Record an interaction and its decision metadata."""

    session.record_command(
        normalize_text(command),
        response.intent,
    )

    if contextual:

        session.record_contextual_command()

        response.metadata.update({
            "intent_score": CONTEXT_MATCH_SCORE,
            "matching_method": "context",
        })

    # Preserve previous explanations when requested.
    # A context reset should not recreate an explanation.
    if response.intent not in (
        "explain",
        "context_reset",
    ):

        session.record_decision(
            score=response.metadata.get(
                "intent_score", 0
            ),

            method=response.metadata.get(
                "matching_method", "none"
            ),

            explanation=(
                response.explanation
                or "Processed the requested command."
            ),
        )

    return response


def process_command(
    command: str,
    session: Session,
) -> Response:
    """Execute the complete command-processing pipeline."""

    # 1. Validate the input.
    try:

        command = validate_command(command)

    except ValueError as error:

        return Response(
            message=str(error),
            intent="invalid",
            success=False,
        )

    normalized = normalize_text(command)

    # 2. Prevent supported negated commands.
    if is_negated_command(normalized):

        response = process_context(
            normalized,
            session,
        )

        return record_response(
            command,
            response,
            session,
            contextual=True,
        )

    # Detect the normal intent once for priority checks.
    result = detect_intent(normalized)

    # 3. Global commands remain accessible.
    if result.intent in ("exit", "help", "explain"):

        response = route_command(
            result,
            session,
        )

        return record_response(
            command,
            response,
            session,
        )

    # 4. Handle active game context.
    game_response = process_game_context(
        normalized,
        session,
    )

    if game_response is not None:

        return record_response(
            command,
            game_response,
            session,
            contextual=True,
        )

    # While a game is active, supported game commands
    # must not trigger unrelated clarification.
    if session.has_active_game():

        response = route_command(
            result,
            session,
        )

        return record_response(
            command,
            response,
            session,
        )

    # 5. Resolve conversational context.
    contextual_response = process_context(
        normalized,
        session,
    )

    if contextual_response is not None:

        return record_response(
            command,
            contextual_response,
            session,
            contextual=True,
        )

    # 6. Prepare typo or ambiguity clarification.
    clarification = prepare_clarification(
        result,
        session,
    )

    if clarification is not None:

        return record_response(
            command,
            clarification,
            session,
        )

    # 7. Execute the recognized normal intent.
    response = route_command(
        result,
        session,
    )

    # 8. Record the completed interaction.
    return record_response(
        command,
        response,
        session,
    )


def run_assistant() -> None:
    """Run the main conversational loop."""

    session = initialize_session()

    while session.is_active:

        command = read_input("\nYou: ")

        response = process_command(
            command,
            session,
        )

        display_response(response)

        if response.should_exit:
            break