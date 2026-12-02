"""Stateful number guessing game for NEXORA AI."""

import random
import re

from dataclasses import dataclass, field

from config.settings import (
    GAME_DIFFICULTIES,
    DEFAULT_GAME_DIFFICULTY,
    GAME_VERY_CLOSE_THRESHOLD,
    GAME_CLOSE_THRESHOLD,
)


@dataclass
class GameState:
    """Represent the current guessing game."""

    difficulty: str

    minimum: int

    maximum: int

    max_attempts: int

    secret_number: int

    attempts_used: int = 0

    status: str = "active"

    guesses: list[int] = field(default_factory=list)

    @property
    def attempts_remaining(self) -> int:
        """Return the remaining number of attempts."""

        return max(
            0,
            self.max_attempts - self.attempts_used,
        )


@dataclass
class GameStats:
    """Store game performance for the current session."""

    games_played: int = 0

    games_won: int = 0

    games_lost: int = 0

    games_cancelled: int = 0

    total_guesses: int = 0

    best_attempts: int | None = None

    @property
    def win_rate(self) -> float:
        """Calculate win rate for completed games."""

        completed = self.games_won + self.games_lost

        if completed == 0:
            return 0.0

        return self.games_won / completed * 100


@dataclass(frozen=True)
class GuessResult:
    """Represent the result of a guessing attempt."""

    message: str

    status: str

    success: bool

    attempts_remaining: int


def create_game(
    difficulty: str = DEFAULT_GAME_DIFFICULTY,
    secret_number: int | None = None,
) -> GameState:
    """Initialize a new guessing game."""

    if difficulty not in GAME_DIFFICULTIES:
        raise ValueError("Unsupported difficulty level.")

    settings = GAME_DIFFICULTIES[difficulty]

    minimum = settings["minimum"]
    maximum = settings["maximum"]

    if secret_number is None:

        secret_number = random.randint(
            minimum,
            maximum,
        )

    if (
        type(secret_number) is not int
        or not minimum <= secret_number <= maximum
    ):
        raise ValueError("Invalid secret number.")

    return GameState(
        difficulty=difficulty,
        minimum=minimum,
        maximum=maximum,
        max_attempts=settings["attempts"],
        secret_number=secret_number,
    )


def parse_guess(text: str) -> int:
    """Extract an integer from a supported guess command."""

    if not isinstance(text, str):
        raise ValueError("Guess must be a string.")

    text = text.strip().lower()

    match = re.fullmatch(
        r"(?:(?:guess|my guess is)\s+)?([+-]?\d+)",
        text,
    )

    if match is None:
        raise ValueError("Please enter a whole number.")

    try:
        return int(match.group(1))

    except ValueError:
        raise ValueError("Invalid number.") from None


def get_proximity_hint(
    guess: int,
    game: GameState,
) -> str:
    """Generate a hint based on relative distance."""

    distance = abs(
        game.secret_number - guess
    )

    range_size = max(
        1,
        game.maximum - game.minimum,
    )

    relative_distance = distance / range_size

    if relative_distance <= GAME_VERY_CLOSE_THRESHOLD:
        return "You are very close!"

    if relative_distance <= GAME_CLOSE_THRESHOLD:
        return "You are getting close!"

    return "You are still far away."


def evaluate_guess(
    game: GameState,
    guess: int,
) -> GuessResult:
    """Validate and evaluate a guessing attempt."""

    if game.status != "active":

        return GuessResult(
            message="This game has already ended.",
            status=game.status,
            success=False,
            attempts_remaining=game.attempts_remaining,
        )

    if (
        type(guess) is not int
        or not game.minimum <= guess <= game.maximum
    ):

        return GuessResult(
            message=(
                f"Enter a whole number between "
                f"{game.minimum} and {game.maximum}."
            ),
            status="active",
            success=False,
            attempts_remaining=game.attempts_remaining,
        )

    if guess in game.guesses:

        return GuessResult(
            message=(
                "You already tried that number. "
                "Choose a different one."
            ),
            status="active",
            success=False,
            attempts_remaining=game.attempts_remaining,
        )

    # Count only valid, unique guesses.
    game.guesses.append(guess)

    game.attempts_used += 1

    # Correct guess.
    if guess == game.secret_number:

        game.status = "won"

        return GuessResult(
            message=(
                f"Correct! The number was "
                f"{game.secret_number}. "
                f"You won in {game.attempts_used} attempt(s)!"
            ),
            status="won",
            success=True,
            attempts_remaining=game.attempts_remaining,
        )

    # No attempts remaining.
    if game.attempts_remaining == 0:

        game.status = "lost"

        return GuessResult(
            message=(
                "No attempts remaining. "
                f"The correct number was {game.secret_number}. "
                "Better luck next time!"
            ),
            status="lost",
            success=True,
            attempts_remaining=0,
        )

    direction = (
        "Too low!"
        if guess < game.secret_number
        else "Too high!"
    )

    proximity = get_proximity_hint(
        guess,
        game,
    )

    return GuessResult(
        message=(
            f"{direction} {proximity} "
            f"Attempts remaining: "
            f"{game.attempts_remaining}."
        ),
        status="active",
        success=True,
        attempts_remaining=game.attempts_remaining,
    )


def cancel_game(game: GameState) -> bool:
    """Cancel an active game."""

    if game.status != "active":
        return False

    game.status = "cancelled"

    return True