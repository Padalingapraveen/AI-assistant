"""Manage terminal input and output."""

from config.settings import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION,
    BANNER_WIDTH,
)

from core.response import Response


def display_banner() -> None:
    """Display the application startup banner."""

    print("=" * BANNER_WIDTH)
    print(APP_NAME.center(BANNER_WIDTH))
    print(APP_DESCRIPTION.center(BANNER_WIDTH))
    print(f"Version: {APP_VERSION}".center(BANNER_WIDTH))
    print("=" * BANNER_WIDTH)


def display_message(message: str) -> None:
    """Display a formatted assistant message."""

    print(f"{APP_NAME}: {message}")


def display_response(response: Response) -> None:
    """Display a structured response."""

    display_message(response.message)


def read_input(prompt: str = "You: ") -> str:
    """Read user input from the terminal."""

    return input(prompt)


def display_error(message: str) -> None:
    """Display a friendly error message."""

    display_message(f"Error: {message}")


def display_separator() -> None:
    """Display a visual separator."""

    print("-" * BANNER_WIDTH)