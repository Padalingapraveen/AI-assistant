"""Reusable input validation functions."""

import math

from config.settings import (
    DEFAULT_USER_NAME,
    MAX_NAME_LENGTH,
    MAX_COMMAND_LENGTH,
)


def validate_name(name: str) -> str:
    """Validate and return a safe user name."""

    if not isinstance(name, str):
        raise ValueError("Name must be a string.")

    name = name.strip()

    if not name:
        return DEFAULT_USER_NAME

    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(
            f"Name cannot exceed {MAX_NAME_LENGTH} characters."
        )

    if not name.isprintable():
        raise ValueError(
            "Name contains invalid control characters."
        )

    if not any(char.isalpha() for char in name):
        raise ValueError(
            "Name must contain at least one letter."
        )

    return name


def validate_command(command: str) -> str:
    """Validate a command before processing."""

    if not isinstance(command, str):
        raise ValueError("Command must be a string.")

    command = command.strip()

    if not command:
        raise ValueError("Please enter a command.")

    if len(command) > MAX_COMMAND_LENGTH:
        raise ValueError(
            f"Command cannot exceed "
            f"{MAX_COMMAND_LENGTH} characters."
        )

    if not command.isprintable():
        raise ValueError(
            "Command contains invalid control characters."
        )

    return command


def validate_number(value: str | int | float) -> float:
    """Convert input to a finite numeric value."""

    if isinstance(value, bool):
        raise ValueError("Boolean values are not valid numbers.")

    if not isinstance(value, (str, int, float)):
        raise ValueError("Please enter a valid number.")

    try:
        number = float(value)

    except (ValueError, TypeError, OverflowError):
        raise ValueError(
            "Please enter a valid number."
        ) from None

    if not math.isfinite(number):
        raise ValueError("Number must be finite.")

    return number