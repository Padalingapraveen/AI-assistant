"""Central configuration for NEXORA AI."""

APP_NAME = "NEXORA AI"
APP_VERSION = "0.4.0"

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