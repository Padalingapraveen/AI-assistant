"""Secure arithmetic and natural-language calculation utilities."""

import math
import operator
import re

from dataclasses import dataclass

from config.settings import (
    MAX_EXPRESSION_LENGTH,
    MAX_OPERAND_ABSOLUTE_VALUE,
    RESULT_SIGNIFICANT_DIGITS,
)

from core.normalizer import normalize_text
from utils.validators import validate_number


# Only these mathematical operations are permitted.
OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


OPERATION_NAMES = {
    "+": "Addition",
    "-": "Subtraction",
    "*": "Multiplication",
    "/": "Division",
}


# Convert supported mathematical words into operators.
WORD_OPERATORS = {
    "multiplied by": "*",
    "divided by": "/",
    "times": "*",
    "plus": "+",
    "minus": "-",
}


# Accept integers, decimal numbers and signed numbers.
NUMBER_PATTERN = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"


EXPRESSION_PATTERN = re.compile(
    rf"({NUMBER_PATTERN})\s*"
    rf"([+\-*/])\s*"
    rf"({NUMBER_PATTERN})"
)


@dataclass(frozen=True)
class CalculationResult:
    """Represent a completed arithmetic operation."""

    left: float
    operator: str
    right: float
    result: float
    expression: str
    explanation: str


def format_number(number: float) -> str:
    """Format a number without unnecessary decimal zeros."""

    if number == 0:
        return "0"

    return format(
        number,
        f".{RESULT_SIGNIFICANT_DIGITS}g"
    )


def extract_expression(command: str) -> str:
    """Extract arithmetic from a supported user command."""

    if not isinstance(command, str):
        raise ValueError("Expression must be a string.")

    expression = normalize_text(command)

    # Remove supported command prefixes.
    expression = re.sub(
        r"^(?:calculate|calculator|compute|solve|what is)\b",
        "",
        expression,
        count=1,
    ).strip()

    # Remove optional trailing polite wording.
    expression = re.sub(
        r"\s+please$",
        "",
        expression,
    ).strip()

    # Translate mathematical words.
    for word, symbol in WORD_OPERATORS.items():

        expression = re.sub(
            rf"\b{re.escape(word)}\b",
            symbol,
            expression,
        )

    if not expression:
        raise ValueError(
            "Enter an expression such as 12 + 8."
        )

    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError(
            "Arithmetic expression is too long."
        )

    return expression


def parse_expression(
    expression: str
) -> tuple[float, str, float]:
    """Validate and parse a two-operand expression."""

    expression = extract_expression(expression)

    match = EXPRESSION_PATTERN.fullmatch(expression)

    if match is None:
        raise ValueError(
            "Invalid expression. Use two numbers and "
            "one operator: +, -, * or /."
        )

    left_text, operation, right_text = match.groups()

    left = validate_number(left_text)
    right = validate_number(right_text)

    if (
        abs(left) > MAX_OPERAND_ABSOLUTE_VALUE
        or abs(right) > MAX_OPERAND_ABSOLUTE_VALUE
    ):
        raise ValueError(
            "Number exceeds the supported operand limit."
        )

    return left, operation, right


def calculate(
    left: float,
    operation: str,
    right: float
) -> float:
    """Perform a validated arithmetic operation."""

    left = validate_number(left)
    right = validate_number(right)

    if operation not in OPERATIONS:
        raise ValueError("Unsupported mathematical operator.")

    if (
        abs(left) > MAX_OPERAND_ABSOLUTE_VALUE
        or abs(right) > MAX_OPERAND_ABSOLUTE_VALUE
    ):
        raise ValueError(
            "Number exceeds the supported operand limit."
        )

    if operation == "/" and right == 0:
        raise ValueError("Division by zero is not allowed.")

    try:
        result = OPERATIONS[operation](left, right)

    except (OverflowError, ZeroDivisionError):
        raise ValueError(
            "The calculation exceeds supported numeric limits."
        ) from None

    if not math.isfinite(result):
        raise ValueError(
            "The calculation produced a non-finite result."
        )

    return result


def solve_expression(command: str) -> CalculationResult:
    """Parse, calculate and explain an arithmetic expression."""

    left, operation, right = parse_expression(command)

    result = calculate(left, operation, right)

    expression = (
        f"{format_number(left)} "
        f"{operation} "
        f"{format_number(right)}"
    )

    explanation = (
        f"Operation: {OPERATION_NAMES[operation]}\n"
        f"First operand: {format_number(left)}\n"
        f"Second operand: {format_number(right)}\n"
        f"Calculation: {expression} = "
        f"{format_number(result)}"
    )

    return CalculationResult(
        left=left,
        operator=operation,
        right=right,
        result=result,
        expression=expression,
        explanation=explanation,
    )