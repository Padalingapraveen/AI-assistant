
"""Application entry point for NEXORA AI."""

import sys

from config.settings import (
    APP_NAME,
    APP_MIN_PYTHON_VERSION,
)


def main() -> int:
    """Start the application safely."""

    if (
        sys.version_info[:2]
        < APP_MIN_PYTHON_VERSION
    ):

        print(
            f"{APP_NAME} requires Python 3.10 "
            "or newer."
        )

        return 1

    from core.assistant import run_assistant

    from utils.console import display_message

    try:

        run_assistant()

        return 0

    except KeyboardInterrupt:

        print()

        display_message(
            "Session interrupted. Goodbye!"
        )

        return 0

    except EOFError:

        print()

        display_message(
            "Input stream closed. Goodbye!"
        )

        return 0


if __name__ == "__main__":

    raise SystemExit(main())
