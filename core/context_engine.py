"""Rule-based contextual intelligence for NEXORA AI."""

import re

from config.settings import (
    CONTEXT_MATCH_SCORE,
    CONFIRMATION_POSITIVE,
    CONFIRMATION_NEGATIVE,
    CONTENT_FOLLOW_UP_COMMANDS,
    CONTEXT_RESET_COMMANDS,
    SESSION_STATS_COMMANDS,
    USER_NAME_COMMANDS,
    NEGATION_PATTERNS,
)

from core.session import Session
from core.response import Response
from core.intent_engine import IntentResult, detect_intent
from core.normalizer import normalize_text
from core.router import route_command

from features.calculator import calculate, format_number
from features.session_analytics import build_session_report


NUMBER_PATTERN = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"

REFERENCE_PATTERN = (
    r"(?:that|it|the result|previous result)"
)


CONTEXT_ARITHMETIC_RULES = (
    (
        r"add\s+(" + NUMBER_PATTERN + r")\s+to\s+"
        + REFERENCE_PATTERN,
        "+",
    ),
    (
        r"subtract\s+(" + NUMBER_PATTERN + r")\s+from\s+"
        + REFERENCE_PATTERN,
        "-",
    ),
    (
        r"multiply\s+" + REFERENCE_PATTERN
        + r"\s+by\s+(" + NUMBER_PATTERN + r")",
        "*",
    ),
    (
        r"divide\s+" + REFERENCE_PATTERN
        + r"\s+by\s+(" + NUMBER_PATTERN + r")",
        "/",
    ),
    (
        REFERENCE_PATTERN
        + r"\s+plus\s+(" + NUMBER_PATTERN + r")",
        "+",
    ),
    (
        REFERENCE_PATTERN
        + r"\s+minus\s+(" + NUMBER_PATTERN + r")",
        "-",
    ),
    (
        REFERENCE_PATTERN
        + r"\s+times\s+(" + NUMBER_PATTERN + r")",
        "*",
    ),
    (
        REFERENCE_PATTERN
        + r"\s+divided by\s+(" + NUMBER_PATTERN + r")",
        "/",
    ),
)


def is_negated_command(command: str) -> bool:
    """Identify supported negative command structures."""

    normalized = normalize_text(command)

    normalized = normalized.replace("’", "'")

    return any(
        re.fullmatch(pattern, normalized)
        for pattern in NEGATION_PATTERNS
    )


def resolve_contextual_arithmetic(
    command: str,
    session: Session,
) -> Response | None:
    """Resolve arithmetic using the previous result."""

    normalized = normalize_text(command)

    for pattern, operation in CONTEXT_ARITHMETIC_RULES:

        match = re.fullmatch(pattern, normalized)

        if match is None:
            continue

        previous = session.last_calculation_result

        if previous is None:

            return Response(
                message=(
                    "There is no previous calculation result. "
                    "Try 'calculate 10 + 5' first."
                ),
                intent="calculator",
                success=False,
                explanation=(
                    "A contextual reference was detected, "
                    "but no previous result exists."
                ),
            )

        operand = match.group(1)

        try:

            value = calculate(
                previous,
                operation,
                operand,
            )

        except ValueError as error:

            return Response(
                message=f"Calculation error: {error}",
                intent="calculator",
                success=False,
                explanation=(
                    "Contextual arithmetic failed validation."
                ),
            )

        expression = (
            f"{format_number(previous)} "
            f"{operation} "
            f"{format_number(float(operand))}"
        )

        session.last_calculation_result = value

        return Response(
            message=(
                f"Using your previous result: "
                f"{expression} = {format_number(value)}"
            ),
            intent="calculator",
            explanation=(
                "Resolved the conversational reference "
                f"using the previous result "
                f"{format_number(previous)}.\n"
                f"Calculation: {expression} = "
                f"{format_number(value)}"
            ),
            metadata={
                "previous_result": previous,
                "operator": operation,
                "operand": float(operand),
                "result": value,
                "context_type": "arithmetic",
            },
        )

    return None
def resolve_content_follow_up(
    command: str,
    session: Session,
) -> Response | None:
    """Continue the previous entertainment category."""

    normalized = normalize_text(command)

    if normalized not in CONTENT_FOLLOW_UP_COMMANDS:
        return None

    category = session.last_content_category

    if category not in ("quote", "joke", "fact"):

        return Response(
            message=(
                "What would you like another of? "
                "Try a quote, joke or fact first."
            ),
            intent="content_follow_up",
            success=False,
            explanation=(
                "No previous entertainment category "
                "is available in session memory."
            ),
        )

    result = IntentResult(
        intent=category,
        score=CONTEXT_MATCH_SCORE,
        method="context",
        normalized_input=category,
        matched_rule="previous content category",
        explanation=(
            f"Resolved '{normalized}' using the "
            f"previous content category: {category}."
        ),
    )

    response = route_command(result, session)

    response.metadata["context_type"] = "content"

    return response

def resolve_pending_context(
    command: str,
    session: Session,
) -> Response | None:
    """Resolve pending typo or ambiguity clarification."""

    normalized = normalize_text(command)

    # Typo confirmation
    if session.pending_suggestion is not None:

        suggestion = session.pending_suggestion

        if normalized in CONFIRMATION_POSITIVE:

            session.clear_pending_context()

            session.confirmed_suggestions += 1

            result = detect_intent(suggestion)

            response = route_command(result, session)

            response.explanation = (
                f"The user confirmed the suggested "
                f"command '{suggestion}'.\n"
                f"{response.explanation or ''}"
            )

            response.metadata["context_type"] = (
                "typo_confirmation"
            )

            return response

        if normalized in CONFIRMATION_NEGATIVE:

            session.clear_pending_context()

            session.rejected_suggestions += 1

            return Response(
                message=(
                    "Suggestion discarded. "
                    "Enter a new command."
                ),
                intent="confirmation",
                explanation=(
                    "The user rejected the pending suggestion."
                ),
            )

        # A new command replaces the old suggestion.
        session.clear_pending_context()

        return None

    # Ambiguity clarification
    if session.pending_candidates:

        candidates = list(session.pending_candidates)

        original = session.pending_original_command or ""

        if normalized in CONFIRMATION_NEGATIVE:

            session.clear_pending_context()

            return Response(
                message="Clarification cancelled.",
                intent="clarification",
            )

        selected = None

        # Select an intent by name.
        if normalized in candidates:

            selected = normalized

        # Select an intent by its displayed number.
        elif normalized.isdigit():

            try:
                index = int(normalized) - 1
            except ValueError:
                index = -1

            if 0 <= index < len(candidates):

                selected = candidates[index]

            else:

                return Response(
                    message=(
                        "Invalid option. Choose a number "
                        f"from 1 to {len(candidates)}."
                    ),
                    intent="clarification",
                    success=False,
                )

        # Resolve natural-language clarification.
        else:

            detected = detect_intent(normalized)

            if detected.intent in candidates:

                selected = detected.intent

        if selected is not None:

            session.clear_pending_context()

            session.resolved_ambiguities += 1

            # Preserve a supported arithmetic expression
            # when the selected intent is calculator.
            resolved_command = normalized

            if normalized.isdigit() or normalized == selected:

                resolved_command = (
                    "calculate"
                    if selected == "calculator"
                    else selected
                )

            result = IntentResult(
                intent=selected,
                score=CONTEXT_MATCH_SCORE,
                method="context",
                normalized_input=resolved_command,
                matched_rule="user clarification",
                explanation=(
                    f"The original command '{original}' "
                    f"was clarified as '{selected}'."
                ),
            )

            response = route_command(result, session)

            response.metadata["context_type"] = (
                "ambiguity_resolution"
            )

            return response

        # Keep waiting when the reply is not understood.
        detected = detect_intent(normalized)

        if detected.intent == "unknown":

            options = ", ".join(candidates)

            return Response(
                message=(
                    f"Please choose one of: {options}, "
                    "or type 'cancel'."
                ),
                intent="clarification",
                success=False,
            )

        # A recognized new command replaces the old request.
        session.clear_pending_context()

    return None


def prepare_clarification(
    result: IntentResult,
    session: Session,
) -> Response | None:
    """Create a pending conversational clarification."""

    if result.ambiguous:

        candidates = [
            candidate.intent
            for candidate in result.candidates
        ]

        session.set_pending_ambiguity(
            candidates,
            result.normalized_input,
        )

        options = "\n".join(
            f"  {index}. {candidate}"
            for index, candidate in enumerate(
                candidates, start=1
            )
        )

        return Response(
            message=(
                "I detected multiple possible commands:\n"
                f"{options}\n"
                "Choose an option by name or number."
            ),
            intent="ambiguous",
            success=False,
            explanation=result.explanation,
            metadata={
                "candidates": candidates,
                "status": "awaiting_clarification",
                "intent_score": result.score,
                "matching_method": result.method,
            },
        )

    if result.intent == "unknown" and result.suggestion:

        session.set_pending_suggestion(
            result.suggestion
        )

        return Response(
            message=(
                f"Did you mean '{result.suggestion}'? "
                "Please answer yes or no."
            ),
            intent="unknown",
            success=False,
            explanation=result.explanation,
            metadata={
                "suggestion": result.suggestion,
                "status": "awaiting_confirmation",
                "intent_score": result.score,
                "matching_method": result.method,
            },
        )

    return None

def process_context(
    command: str,
    session: Session,
) -> Response | None:
    """Process supported context-aware commands."""

    normalized = normalize_text(command)

    # Negation protection
    if is_negated_command(normalized):

        session.clear_pending_context()

        return Response(
            message=(
                "Understood. "
                "I will not execute that command."
            ),
            intent="negation",
            explanation=(
                "A supported negation pattern was detected. "
                "Command execution was prevented."
            ),
        )

    # Context reset
    if normalized in CONTEXT_RESET_COMMANDS:

        session.clear_conversation_context()

        return Response(
            message=(
                "Conversation context cleared. "
                "Your name and session statistics "
                "have been preserved."
            ),
            intent="context_reset",
            explanation=(
                "Temporary conversational references "
                "were reset."
            ),
        )

    # Session analytics
    if normalized in SESSION_STATS_COMMANDS:

        return Response(
            message=build_session_report(session),
            intent="session_stats",
            explanation=(
                "Generated analytics using "
                "current session memory."
            ),
        )

    # Identity memory
    if normalized in USER_NAME_COMMANDS:

        return Response(
            message=(
                f"Your name is {session.user_name}."
            ),
            intent="user_memory",
            explanation=(
                "Retrieved the user's name "
                "from session memory."
            ),
        )

    # Resolve pending conversational actions.
    response = resolve_pending_context(
        normalized,
        session,
    )

    if response is not None:
        return response

    # Resolve contextual arithmetic.
    response = resolve_contextual_arithmetic(
        normalized,
        session,
    )

    if response is not None:
        return response

    # Resolve entertainment continuation.
    response = resolve_content_follow_up(
        normalized,
        session,
    )

    if response is not None:
        return response

    # No context rule matched.
    return None