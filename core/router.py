"""Route recognized intents to appropriate handlers."""

from core.session import Session
from core.response import Response
from core.intent_engine import IntentResult


def handle_greeting(
    result: IntentResult,
    session: Session
) -> Response:
    """Generate a personalized greeting."""

    return Response(
        message=(
            f"Hello, {session.user_name}! "
            "How can I assist you?"
        ),
        intent="greeting",
    )


def handle_exit(
    result: IntentResult,
    session: Session
) -> Response:
    """End the current session gracefully."""

    session.end_session()

    return Response(
        message=(
            f"Goodbye, {session.user_name}! "
            "Have a great day."
        ),
        intent="exit",
        should_exit=True,
    )


def handle_explain(
    result: IntentResult,
    session: Session
) -> Response:
    """Explain the previous recognition decision."""

    if not session.last_explanation:

        return Response(
            message=(
                "There is no previous decision "
                "to explain yet."
            ),
            intent="explain",
            success=False,
        )

    return Response(
        message=(
            "Here is my previous decision:\n"
            f"{session.last_explanation}"
        ),
        intent="explain",
    )


def handle_help(
    result: IntentResult,
    session: Session
) -> Response:
    """Display available commands and planned features."""

    message = (
        "Currently available commands:\n"
        "  hello   - Personalized greeting\n"
        "  explain - Explain the previous decision\n"
        "  help    - Display this menu\n"
        "  exit    - Close the assistant\n\n"
        "Recognized features under development:\n"
        "  time, date, calculate, quote, joke, fact,\n"
        "  game, recommend, perceptron"
    )

    return Response(
        message=message,
        intent="help",
    )


def handle_unknown(
    result: IntentResult,
    session: Session
) -> Response:
    """Handle unknown commands and typo suggestions."""

    if result.suggestion:

        message = (
            "I'm not sure I understood that. "
            f"Did you mean '{result.suggestion}'? "
            "Please enter the suggested command."
        )

    else:

        message = (
            "I'm not sure I understood that. "
            "Type 'help' to see what I can do."
        )

    return Response(
        message=message,
        intent="unknown",
        success=False,
    )


def handle_ambiguous(
    result: IntentResult,
    session: Session
) -> Response:
    """Request clarification for competing intents."""

    options = ", ".join(
        candidate.intent
        for candidate in result.candidates
    )

    return Response(
        message=(
            "I detected multiple possible commands: "
            f"{options}. "
            "Please enter one command at a time."
        ),
        intent="ambiguous",
        success=False,
    )


def handle_pending_feature(
    result: IntentResult,
    session: Session
) -> Response:
    """Acknowledge a recognized but unfinished feature."""

    return Response(
        message=(
            f"I recognized your '{result.intent}' request, "
            f"{session.user_name}. "
            "This feature is under development."
        ),
        intent=result.intent,
        success=False,
        metadata={
            "status": "not_implemented"
        },
    )


# Map implemented intents to their handler functions.
HANDLERS = {
    "greeting": handle_greeting,
    "exit": handle_exit,
    "explain": handle_explain,
    "help": handle_help,
    "unknown": handle_unknown,
    "ambiguous": handle_ambiguous,
}


def route_command(
    result: IntentResult,
    session: Session
) -> Response:
    """Execute the handler for a recognized intent."""

    handler = HANDLERS.get(
        result.intent,
        handle_pending_feature,
    )

    response = handler(result, session)

    # Attach recognition information.
    response.explanation = result.explanation

    response.metadata.update({
        "intent_score": result.score,
        "matching_method": result.method,
        "matched_rule": result.matched_rule,
    })

    return response