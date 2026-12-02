"""Entry point for the NEXORA AI application."""

from config.settings import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION,
    DEFAULT_USER_NAME,
    EXIT_COMMANDS,
)


def display_banner():
    """Display the application startup banner."""

    print("=" * 65)
    print(APP_NAME.center(65))
    print(APP_DESCRIPTION.center(65))
    print(f"Version: {APP_VERSION}".center(65))
    print("=" * 65)


def main():
    """Initialize and run the assistant."""

    display_banner()

    print(f"\n{APP_NAME}: Hello! Welcome to NEXORA AI.")

    user_name = input(
        f"{APP_NAME}: What is your name? "
    ).strip()

    if not user_name:
        user_name = DEFAULT_USER_NAME

    print(f"\n{APP_NAME}: Nice to meet you, {user_name}!")
    print(f"{APP_NAME}: The system is ready.")
    print(f"{APP_NAME}: Type 'exit' to close the assistant.")

    while True:

        command = input("\nYou: ").strip().lower()

        if command in EXIT_COMMANDS:

            print(
                f"\n{APP_NAME}: Goodbye, {user_name}!"
                " Have a great day."
            )

            break

        elif not command:

            print(f"{APP_NAME}: Please enter a command.")

        else:

            print(
                f"{APP_NAME}: Command received: {command}"
            )


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print(f"\n\n{APP_NAME}: Session ended safely.")