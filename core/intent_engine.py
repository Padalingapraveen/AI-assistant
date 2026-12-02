"""Hybrid rule-based intent recognition engine."""

import re

from dataclasses import dataclass, field
from difflib import get_close_matches

from config.intents import INTENTS

from config.settings import (
    EXACT_MATCH_SCORE,
    PATTERN_MATCH_SCORE,
    KEYWORD_BASE_SCORE,
    KEYWORD_BONUS,
    MAX_KEYWORD_SCORE,
    MIN_INTENT_SCORE,
    AMBIGUITY_MARGIN,
    FUZZY_MATCH_THRESHOLD,
)

from core.normalizer import normalize_text, tokenize


@dataclass
class IntentCandidate:
    """Represent a possible matching intent."""

    intent: str
    score: int
    method: str
    matched_rule: str


@dataclass
class IntentResult:
    """Represent the final recognition decision."""

    intent: str = "unknown"

    score: int = 0

    method: str = "none"

    normalized_input: str = ""

    matched_rule: str = ""

    candidates: list[IntentCandidate] = field(
        default_factory=list
    )

    ambiguous: bool = False

    suggestion: str | None = None

    explanation: str = ""


def score_intent(
    command: str,
    tokens: set[str],
    intent: str,
    rules: dict
) -> IntentCandidate | None:
    """Calculate the strongest matching rule."""

    # Technique 1: Exact matching
    if command in rules["exact"]:

        return IntentCandidate(
            intent=intent,
            score=EXACT_MATCH_SCORE,
            method="exact",
            matched_rule=command,
        )

    # Technique 2: Regular expression matching
    for pattern in rules["patterns"]:

        if re.fullmatch(pattern, command):

            return IntentCandidate(
                intent=intent,
                score=PATTERN_MATCH_SCORE,
                method="pattern",
                matched_rule=pattern,
            )

    # Technique 3: Keyword matching
    matched_keywords = tokens.intersection(
        rules["keywords"]
    )

    if matched_keywords:

        score = min(
            KEYWORD_BASE_SCORE
            + KEYWORD_BONUS
            * (len(matched_keywords) - 1),
            MAX_KEYWORD_SCORE,
        )

        return IntentCandidate(
            intent=intent,
            score=score,
            method="keyword",
            matched_rule=", ".join(
                sorted(matched_keywords)
            ),
        )

    return None


def suggest_command(command: str) -> str | None:
    """Suggest a similar known command."""

    # Restrict typo suggestions to short,
    # single-word commands.
    if not command or " " in command:
        return None

    if len(command) < 3:
        return None

    known_commands = sorted({
        alias
        for rules in INTENTS.values()
        for alias in rules["exact"]
        if " " not in alias
    })

    matches = get_close_matches(
        command,
        known_commands,
        n=1,
        cutoff=FUZZY_MATCH_THRESHOLD,
    )

    return matches[0] if matches else None


def detect_intent(text: str) -> IntentResult:
    """Identify user intent using hybrid rules."""

    command = normalize_text(text)

    if not command:

        return IntentResult(
            normalized_input=command,
            explanation="No meaningful input was provided.",
        )

    tokens = set(tokenize(command))

    candidates = []

    # Evaluate every registered intent.
    for intent, rules in INTENTS.items():

        candidate = score_intent(
            command,
            tokens,
            intent,
            rules,
        )

        if candidate is not None:

            if candidate.score >= MIN_INTENT_SCORE:
                candidates.append(candidate)

    # Sort by descending score.
    candidates.sort(
        key=lambda item: item.score,
        reverse=True,
    )

    # No recognized intent.
    if not candidates:

        suggestion = suggest_command(command)

        return IntentResult(
            normalized_input=command,
            suggestion=suggestion,
            explanation=(
                "No exact, pattern or keyword "
                "rule matched the command."
            ),
        )

    best = candidates[0]

    # Find competing candidates with close scores.
    close_candidates = [
        candidate
        for candidate in candidates
        if best.score - candidate.score
        <= AMBIGUITY_MARGIN
    ]

    # Exact matches have priority over weaker rules.
    if best.method == "exact":

        close_candidates = [
            candidate
            for candidate in close_candidates
            if candidate.method == "exact"
        ]

    # Handle ambiguous commands.
    if len(close_candidates) > 1:

        names = ", ".join(
            candidate.intent
            for candidate in close_candidates
        )

        return IntentResult(
            intent="ambiguous",
            score=best.score,
            method="ambiguity",
            normalized_input=command,
            candidates=close_candidates,
            ambiguous=True,
            explanation=(
                f"Multiple competing intents: {names}."
            ),
        )

    # Return the strongest recognized intent.
    return IntentResult(
        intent=best.intent,
        score=best.score,
        method=best.method,
        normalized_input=command,
        matched_rule=best.matched_rule,
        candidates=candidates,
        explanation=(
            f"Selected '{best.intent}' using "
            f"{best.method} matching. "
            f"Matched rule: {best.matched_rule}. "
            f"Rule score: {best.score}/100."
        ),
    )