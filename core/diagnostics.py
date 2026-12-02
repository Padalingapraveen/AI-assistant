
"""Read-only application configuration diagnostics."""

import re
import sys

from dataclasses import dataclass

from config.intents import INTENTS

from config.command_catalog import COMMAND_CATALOG

from config.settings import (
    APP_MIN_PYTHON_VERSION,
    HELP_CATEGORY_ORDER,
)

from core.normalizer import normalize_text

from features.perceptron import perceptron_demo

from features.neural_network import forward_xor


@dataclass(frozen=True)
class DiagnosticCheck:

    name: str
    passed: bool
    details: str


def check_python_version() -> DiagnosticCheck:

    compatible = (
        sys.version_info[:2]
        >= APP_MIN_PYTHON_VERSION
    )

    return DiagnosticCheck(
        "Python compatibility",
        compatible,
        "Python 3.10 or newer is required.",
    )


def check_intent_structure(
    intents: dict,
) -> DiagnosticCheck:

    errors = []

    if not intents:

        errors.append(
            "No intents are configured."
        )

    for intent, rules in intents.items():

        if not isinstance(rules, dict):

            errors.append(
                f"{intent}: invalid rule structure"
            )

            continue

        for key in (
            "exact",
            "patterns",
            "keywords",
        ):

            values = rules.get(key)

            if not isinstance(
                values,
                (tuple, list),
            ):

                errors.append(
                    f"{intent}: invalid {key}"
                )

                continue

            if any(
                not isinstance(value, str)
                or not value.strip()
                for value in values
            ):

                errors.append(
                    f"{intent}: invalid {key} entry"
                )

    return DiagnosticCheck(
        "Intent structure",
        not errors,
        "; ".join(errors)
        if errors
        else "All intent definitions are valid.",
    )


def check_regex_patterns(
    intents: dict,
) -> DiagnosticCheck:

    errors = []

    for intent, rules in intents.items():

        if not isinstance(rules, dict):

            continue

        patterns = rules.get("patterns", ())

        if not isinstance(patterns, (tuple, list)):

            errors.append(
                f"{intent}: invalid pattern collection"
            )

            continue

        for pattern in patterns:

            try:

                re.compile(pattern)

            except (re.error, TypeError):

                errors.append(
                    f"{intent}: {pattern}"
                )

    return DiagnosticCheck(
        "Regular expression patterns",
        not errors,
        "; ".join(errors)
        if errors
        else "All regular expressions compile.",
    )


def check_duplicate_aliases(
    intents: dict,
) -> DiagnosticCheck:

    owners = {}

    conflicts = []

    for intent, rules in intents.items():

        if not isinstance(rules, dict):

            continue

        aliases = rules.get("exact", ())

        if not isinstance(aliases, (tuple, list)):

            continue

        for alias in aliases:

            if not isinstance(alias, str):

                continue

            alias = normalize_text(alias)

            if alias in owners:

                if owners[alias] != intent:

                    conflicts.append(
                        f"'{alias}': "
                        f"{owners[alias]} and {intent}"
                    )

            else:

                owners[alias] = intent

    return DiagnosticCheck(
        "Duplicate exact aliases",
        not conflicts,
        "; ".join(conflicts)
        if conflicts
        else "No conflicting exact aliases.",
    )


def check_handler_registration(
    intents: dict,
    handlers: dict,
) -> DiagnosticCheck:

    invalid = [
        intent
        for intent in intents
        if not callable(
            handlers.get(intent)
        )
    ]

    return DiagnosticCheck(
        "Handler registration",
        not invalid,
        "Missing or invalid handlers: "
        + ", ".join(invalid)
        if invalid
        else "Every configured intent has a handler.",
    )


def check_command_catalog(
    intents: dict,
    catalog=COMMAND_CATALOG,
) -> DiagnosticCheck:

    errors = []

    seen_commands = set()

    for entry in catalog:

        if entry.intent not in intents:

            errors.append(
                f"Unknown intent: {entry.intent}"
            )

        if entry.category not in HELP_CATEGORY_ORDER:

            errors.append(
                f"Unknown category: {entry.category}"
            )

        command = normalize_text(entry.command)

        if command in seen_commands:

            errors.append(
                f"Duplicate command: {command}"
            )

        seen_commands.add(command)

        if not entry.description.strip():

            errors.append(
                f"Missing description: {command}"
            )

        if not entry.example.strip():

            errors.append(
                f"Missing example: {command}"
            )

    return DiagnosticCheck(
        "Command catalog",
        not errors,
        "; ".join(errors)
        if errors
        else "Command documentation is consistent.",
    )


def check_neural_computation() -> DiagnosticCheck:

    try:

        neuron = perceptron_demo([2, 1, 3])

        xor_outputs = tuple(
            forward_xor(a, b).output
            for a, b in (
                (0, 0),
                (0, 1),
                (1, 0),
                (1, 1),
            )
        )

        passed = (
            neuron.output == 1
            and abs(neuron.weighted_sum - 2.1) < 1e-9
            and xor_outputs == (0, 1, 1, 0)
        )

    except Exception as error:

        return DiagnosticCheck(
            "Neural computation",
            False,
            f"Computation failed: "
            f"{type(error).__name__}",
        )

    return DiagnosticCheck(
        "Neural computation",
        passed,
        "Perceptron and XOR checks passed."
        if passed
        else "Unexpected neural computation output.",
    )


def run_diagnostics(
    handlers: dict,
    intents: dict | None = None,
) -> tuple[DiagnosticCheck, ...]:

    if intents is None:

        intents = INTENTS

    return (

        check_python_version(),

        check_intent_structure(intents),

        check_regex_patterns(intents),

        check_duplicate_aliases(intents),

        check_handler_registration(
            intents,
            handlers,
        ),

        check_command_catalog(intents),

        check_neural_computation(),
    )


def build_diagnostics_message(
    checks: tuple[DiagnosticCheck, ...],
) -> str:

    lines = [
        "NEXORA AI — SYSTEM DIAGNOSTICS",
        "=" * 45,
    ]

    for check in checks:

        status = (
            "PASS"
            if check.passed
            else "FAIL"
        )

        lines.append(
            f"[{status}] {check.name}"
        )

        lines.append(
            f"       {check.details}"
        )

    passed = sum(
        check.passed
        for check in checks
    )

    lines.extend([
        "",
        f"Checks passed: {passed}/{len(checks)}",

        "System status: HEALTHY"
        if checks and passed == len(checks)
        else "System status: REVIEW REQUIRED",

        "Scope: Configuration and computation checks.",
    ])

    return "\n".join(lines)
