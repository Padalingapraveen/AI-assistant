"""Route recognized intents to appropriate handlers."""

from core.session import Session
from core.response import Response
from core.intent_engine import IntentResult
import re

from datetime import datetime

from features.greetings import (
    build_greeting,
    build_farewell,
    get_greeting_period,
)

from features.datetime_utils import (
    get_current_date,
    get_current_time,
    get_day_name,
)

from features.calculator import (
    solve_expression,
    format_number,
)

def handle_greeting(
    result: IntentResult,
    session: Session
) -> Response:
    """Generate a personalized, time-aware greeting."""

    now = datetime.now()

    period = get_greeting_period(now.hour)

    return Response(
        message=build_greeting(
            session.user_name,
            current_time=now,
        ),
        intent="greeting",
        explanation=(
            f"Current hour: {now.hour}. "
            f"Matched greeting period: {period}."
        ),
        metadata={
            "greeting_period": period,
        },
    )

def handle_exit(
    result: IntentResult,
    session: Session
) -> Response:
    """End the current session gracefully."""

    session.end_session()

    return Response(
        message=build_farewell(session.user_name),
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
    """Display implemented and planned commands."""

    message = (
        "Available commands:\n"
        "  hello       - Personalized greeting\n"
        "  date        - Current date\n"
        "  time        - Current time\n"
        "  calculate   - Secure arithmetic\n"
        "  explain     - Explain the previous decision\n"
        "  help        - Display this menu\n"
        "  exit        - Close the assistant\n\n"

        "Calculator examples:\n"
        "  calculate 12 + 8\n"
        "  25 * 4\n"
        "  what is 50 divided by 2\n\n"

        "Features under development:\n"
        "  quote, joke, fact, game, recommend, perceptron"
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

def handle_date(
    result: IntentResult,
    session: Session
) -> Response:
    """Return the current local date."""

    now = datetime.now()

    if result.normalized_input == "what day is it":

        value = get_day_name(now)

        message = (
            f"{session.user_name}, today is {value}."
        )

    else:

        value = get_current_date(now)

        message = (
            f"{session.user_name}, today's date is {value}."
        )

    return Response(
        message=message,
        intent="date",
        explanation=(
            "Retrieved the current date from "
            "the local system clock."
        ),
        metadata={
            "date": now.date().isoformat(),
            "formatted_value": value,
        },
    )
def handle_time(
    result: IntentResult,
    session: Session
) -> Response:
    """Return the current local system time."""

    use_24_hour = bool(
        re.search(
            r"\b24[- ]hour\b",
            result.normalized_input,
        )
    )

    now = datetime.now()

    value = get_current_time(
        use_24_hour=use_24_hour,
        current_time=now,
    )

    return Response(
        message=(
            f"{session.user_name}, "
            f"the current time is {value}."
        ),
        intent="time",
        explanation=(
            "Retrieved the local system time "
            f"using {'24' if use_24_hour else '12'}-hour format."
        ),
        metadata={
            "time": value,
            "format": (
                "24-hour"
                if use_24_hour
                else "12-hour"
            ),
        },
    )
def handle_calculator(
    result: IntentResult,
    session: Session
) -> Response:
    """Perform secure arithmetic and store the result."""

    command = result.normalized_input

    if command in ("calculate", "calculator"):

        return Response(
            message=(
                "Enter an expression such as:\n"
                "  calculate 12 + 8\n"
                "  25 * 4\n"
                "  what is 50 divided by 2"
            ),
            intent="calculator",
            metadata={
                "status": "awaiting_expression",
            },
        )

    try:

        calculation = solve_expression(command)

    except ValueError as error:

        return Response(
            message=f"Calculation error: {error}",
            intent="calculator",
            success=False,
            explanation=(
                "Arithmetic validation rejected the input: "
                f"{error}"
            ),
        )

    # Store only successful calculation results.
    session.last_calculation_result = calculation.result

    return Response(
        message=(
            f"{calculation.expression} = "
            f"{format_number(calculation.result)}"
        ),
        intent="calculator",
        explanation=calculation.explanation,
        metadata={
            "left_operand": calculation.left,
            "operator": calculation.operator,
            "right_operand": calculation.right,
            "result": calculation.result,
        },
    )
# Map implemented intents to their handler functions.
HANDLERS = {
    "greeting": handle_greeting,
    "date": handle_date,
    "time": handle_time,
    "calculator": handle_calculator,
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
    """Execute and explain a recognized command."""

    handler = HANDLERS.get(
        result.intent,
        handle_pending_feature,
    )

    response = handler(result, session)

    feature_explanation = response.explanation

    if feature_explanation:

        response.explanation = (
            f"{result.explanation}\n\n"
            f"{feature_explanation}"
        )

    else:

        response.explanation = result.explanation

    response.metadata.update({
        "intent_score": result.score,
        "matching_method": result.method,
        "matched_rule": result.matched_rule,
    })

    return response