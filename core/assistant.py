"""Coordinate the NEXORA AI application lifecycle."""

from config.settings import APP_NAME

from core.session import Session
from core.response import Response
from core.intent_engine import detect_intent
from core.router import route_command
from features.greetings import build_welcome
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


def initialize_session() -> Session:
    """Welcome the user and initialize a session."""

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


def process_command(
    command: str,
    session: Session
) -> Response:
    """Validate, recognize, route and record commands."""

    # Step 1: Validate user input.
    try:

        command = validate_command(command)

    except ValueError as error:

        return Response(
            message=str(error),
            intent="invalid",
            success=False,
        )

    # Step 2: Detect the user's intention.
    result = detect_intent(command)

    # Step 3: Execute the appropriate handler.
    response = route_command(result, session)

    # Step 4: Record the command in session memory.
    session.record_command(
        result.normalized_input,
        result.intent,
    )

    # Preserve the previous explanation when
    # the user requests an explanation.
    if result.intent != "explain":

     session.record_decision(
        score=result.score,
        method=result.method,
        explanation=(
            response.explanation
            or result.explanation
        ),
    )

    # Step 5: Return the structured response.
    return response


def run_assistant() -> None:
    """Run the assistant until the session ends."""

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