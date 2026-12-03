"""Central configuration for NEXORA AI."""

APP_NAME = "NEXORA AI"
APP_VERSION = "1.0.0"

APP_DEVELOPMENT_STAGE = "Stable Release"
APP_DESCRIPTION = (
    "Explainable, Rule-Based Offline Virtual Assistant"
)

DEFAULT_USER_NAME = "Guest"

EXIT_COMMANDS = ("exit", "quit", "bye")

# Console configuration
BANNER_WIDTH = 65

# Input validation
MAX_NAME_LENGTH = 50
MAX_COMMAND_LENGTH = 500

# Session configuration
MAX_HISTORY_SIZE = 20

# Intent recognition configuration
EXACT_MATCH_SCORE = 100
PATTERN_MATCH_SCORE = 90

KEYWORD_BASE_SCORE = 60
KEYWORD_BONUS = 10
MAX_KEYWORD_SCORE = 80

MIN_INTENT_SCORE = 60
AMBIGUITY_MARGIN = 10

# Typo detection configuration
FUZZY_MATCH_THRESHOLD = 0.72

# Game configuration
GAME_MIN_NUMBER = 1
GAME_MAX_NUMBER = 20
GAME_MAX_ATTEMPTS = 5

# Greeting configuration
MORNING_START_HOUR = 5
AFTERNOON_START_HOUR = 12
EVENING_START_HOUR = 17
NIGHT_START_HOUR = 21

# Date and time configuration
DATE_FORMAT = "%A, %d %B %Y"
TIME_FORMAT_12 = "%I:%M:%S %p"
TIME_FORMAT_24 = "%H:%M:%S"

# Calculator configuration
MAX_EXPRESSION_LENGTH = 100
MAX_OPERAND_ABSOLUTE_VALUE = 1_000_000_000_000
RESULT_SIGNIFICANT_DIGITS = 12

# Entertainment configuration
CONTENT_CATEGORIES = ("quote", "joke", "fact")

# Number guessing game difficulty levels
GAME_DIFFICULTIES = {
    "easy": {
        "minimum": GAME_MIN_NUMBER,
        "maximum": GAME_MAX_NUMBER,
        "attempts": GAME_MAX_ATTEMPTS,
    },

    "medium": {
        "minimum": 1,
        "maximum": 50,
        "attempts": 7,
    },

    "hard": {
        "minimum": 1,
        "maximum": 100,
        "attempts": 8,
    },
}

DEFAULT_GAME_DIFFICULTY = "easy"

GAME_CANCEL_COMMANDS = (
    "cancel",
    "stop",
    "stop game",
    "cancel game",
)

GAME_RESTART_COMMANDS = (
    "restart",
    "restart game",
)

# Relative distance thresholds for proximity hints
GAME_VERY_CLOSE_THRESHOLD = 0.10
GAME_CLOSE_THRESHOLD = 0.25

# Contextual intelligence configuration

CONTEXT_MATCH_SCORE = 100

CONFIRMATION_POSITIVE = (
    "yes",
    "y",
    "yeah",
    "sure",
    "correct",
    "confirm",
    "okay",
)

CONFIRMATION_NEGATIVE = (
    "no",
    "n",
    "nope",
    "cancel",
)

CONTENT_FOLLOW_UP_COMMANDS = (
    "another",
    "another one",
    "one more",
    "give me another",
    "tell me another",
    "more please",
)

CONTEXT_RESET_COMMANDS = (
    "clear context",
    "reset context",
    "forget previous context",
)

SESSION_STATS_COMMANDS = (
    "session stats",
    "session statistics",
    "show session stats",
    "show my activity",
    "session analytics",
)

USER_NAME_COMMANDS = (
    "what is my name",
    "do you remember my name",
    "tell me my name",
    "who am i",
)

NEGATION_PATTERNS = (
    r"^(?:please\s+)?(?:do not|don't|dont|never)\s+.+",
    r"^(?:please\s+)?stop yourself from\s+.+",
)
# AI and ML demonstration settings

MAX_CLASSIFICATION_LENGTH = 400

POSITIVE_CLASSIFICATION_THRESHOLD = 1

NEGATIVE_CLASSIFICATION_THRESHOLD = -1

MIN_ACTIVITY_RATING = 1

MAX_ACTIVITY_RATING = 10

LOW_ENERGY_THRESHOLD = 4

HIGH_WORKLOAD_THRESHOLD = 7

# Deep Learning Laboratory settings

SUPPORTED_ACTIVATIONS = (
    "step",
    "sigmoid",
    "relu",
)

DEFAULT_ACTIVATION = "step"

MIN_NEURON_INPUTS = 2

MAX_NEURON_INPUTS = 3

MAX_NEURAL_INPUT_VALUE = 1000

NEURAL_OUTPUT_PRECISION = 6
# System Integration settings

APP_MODE = "Offline"

APP_ENGINE = "Explainable Rule-Based Intelligence"

APP_MIN_PYTHON_VERSION = (3, 10)

APP_DEVELOPMENT_STAGE = "System Integration"

SYSTEM_COMMANDS = (
    "about",
    "version",
    "diagnostics",
)

HELP_CATEGORY_ORDER = (
    "Core Utilities",
    "Entertainment",
    "Games",
    "Contextual Intelligence",
    "AI and ML Laboratory",
    "Deep Learning Laboratory",
    "System",
)
# Quality assurance configuration

FUZZ_TEST_SEED = 42

FUZZ_TEST_ITERATIONS = 500

BENCHMARK_ITERATIONS = 1000

PERFORMANCE_TARGET_MS = 100