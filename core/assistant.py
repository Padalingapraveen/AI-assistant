"""Coordinate the NEXORA AI application lifecycle."""

from config.settings import APP_NAME, EXIT_COMMANDS

from core.session import Session
from core.response import Response
from core.normalizer import normalize_text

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
        f"Nice to meet you, {session.user_name}!"
    )

    display_message("The system is ready.")

    display_message(
        "Type 'exit' to close the assistant."
    )

    return session


def process_command(
    command: str,
    session: Session
) -> Response:
    """Validate, normalize and process a command."""

    try:
        command = validate_command(command)

    except ValueError as error:
        return Response(
            message=str(error),
            intent="invalid",
            success=False,
        )

    normalized = normalize_text(command)

    # Handle exit commands
    if normalized in EXIT_COMMANDS:

        session.record_command(normalized, "exit")

        session.end_session()

        return Response(
            message=(
                f"Goodbye, {session.user_name}! "
                "Have a great day."
            ),
            intent="exit",
            should_exit=True,
        )

    # Temporary greeting recognition
    if normalized in ("hello", "hi", "hey"):

        session.record_command(normalized, "greeting")

        return Response(
            message=(
                f"Hello, {session.user_name}! "
                "How can I assist you?"
            ),
            intent="greeting",
        )

    # Temporary fallback until the intent engine is built
    session.record_command(normalized, "unknown")

    return Response(
        message=(
            "I'm not sure I understood that. "
            "More commands will be available soon."
        ),
        intent="unknown",
        success=False,
    )


def run_assistant() -> None:
    """Run the assistant until the session ends."""

    session = initialize_session()

    while session.is_active:

        command = read_input("\nYou: ")

        response = process_command(command, session)

        display_response(response)

        if response.should_exit:
            break