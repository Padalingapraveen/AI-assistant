"""Central configuration for NEXORA AI."""

APP_NAME = "NEXORA AI"
APP_VERSION = "0.2.0"

APP_DESCRIPTION = (
    "Explainable, Rule-Based Offline Virtual Assistant"
)

DEFAULT_USER_NAME = "Guest"

EXIT_COMMANDS = ("exit", "quit", "bye")

# Console configuration
BANNER_WIDTH = 65

# Input validation limits
MAX_NAME_LENGTH = 50
MAX_COMMAND_LENGTH = 500

# Maximum number of recent commands stored in memory
MAX_HISTORY_SIZE = 20

# Number guessing game configuration
GAME_MIN_NUMBER = 1
GAME_MAX_NUMBER = 20
GAME_MAX_ATTEMPTS = 5