"""Entry point for NEXORA AI."""

from core.assistant import run_assistant
from utils.console import display_message


def main() -> None:
    """Start the virtual assistant."""

    try:
        run_assistant()

    except KeyboardInterrupt:
        print()
        display_message("Session interrupted. Goodbye!")

    except EOFError:
        print()
        display_message("Input closed. Session ended safely.")


if __name__ == "__main__":
    main()