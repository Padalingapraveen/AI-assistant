
"""Centralized documentation for NEXORA commands."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CommandInfo:

    intent: str
    command: str
    category: str
    description: str
    example: str


COMMAND_CATALOG = (

    # Core Utilities

    CommandInfo(
        "greeting",
        "hello",
        "Core Utilities",
        "Receive a personalized greeting.",
        "hello",
    ),

    CommandInfo(
        "date",
        "date",
        "Core Utilities",
        "Display the current date.",
        "what day is it",
    ),

    CommandInfo(
        "time",
        "time",
        "Core Utilities",
        "Display the current local time.",
        "time in 24-hour format",
    ),

    CommandInfo(
        "calculator",
        "calculate",
        "Core Utilities",
        "Perform safe arithmetic calculations.",
        "calculate 25 * 4",
    ),

    # Entertainment

    CommandInfo(
        "quote",
        "quote",
        "Entertainment",
        "Receive a motivational quote.",
        "another quote",
    ),

    CommandInfo(
        "joke",
        "joke",
        "Entertainment",
        "Receive a random joke.",
        "tell me a joke",
    ),

    CommandInfo(
        "fact",
        "fact",
        "Entertainment",
        "Discover an interesting fact.",
        "another fact",
    ),

    # Games

    CommandInfo(
        "game",
        "game",
        "Games",
        "Start a number guessing game.",
        "play medium",
    ),

    CommandInfo(
        "game_stats",
        "game stats",
        "Games",
        "Display game performance statistics.",
        "game stats",
    ),

    # Contextual Intelligence

    CommandInfo(
        "calculator",
        "multiply that by 2",
        "Contextual Intelligence",
        "Reuse the previous calculation result.",
        "multiply that by 2",
    ),

    CommandInfo(
        "joke",
        "another one",
        "Contextual Intelligence",
        "Request more content of the last category.",
        "another one",
    ),

    # AI and ML Laboratory

    CommandInfo(
        "recommendation",
        "recommend",
        "AI and ML Laboratory",
        "Receive a rule-based activity recommendation.",
        "what should i do now",
    ),

    # Deep Learning Laboratory

    CommandInfo(
        "perceptron",
        "perceptron",
        "Deep Learning Laboratory",
        "Explore artificial neuron computation.",
        "perceptron 2 1 3",
    ),

    CommandInfo(
        "perceptron",
        "neuron sigmoid",
        "Deep Learning Laboratory",
        "Demonstrate sigmoid activation.",
        "neuron sigmoid 2 1 3",
    ),

    CommandInfo(
        "perceptron",
        "neuron relu",
        "Deep Learning Laboratory",
        "Demonstrate ReLU activation.",
        "neuron relu 2 1 3",
    ),

    CommandInfo(
        "logic_gate",
        "logic gates",
        "Deep Learning Laboratory",
        "Explore perceptron-based logic gates.",
        "logic xor 1 0",
    ),

    CommandInfo(
        "neural_network",
        "network",
        "Deep Learning Laboratory",
        "Run a multilayer XOR network.",
        "network 1 0",
    ),

    # System

    CommandInfo(
        "explain",
        "explain",
        "System",
        "Explain the previous decision.",
        "explain",
    ),

    CommandInfo(
        "help",
        "help",
        "System",
        "Display available commands.",
        "help calculator",
    ),

    CommandInfo(
        "about",
        "about",
        "System",
        "Display application information.",
        "about",
    ),

    CommandInfo(
        "version",
        "version",
        "System",
        "Display the application version.",
        "version",
    ),

    CommandInfo(
        "diagnostics",
        "diagnostics",
        "System",
        "Check application configuration.",
        "diagnostics",
    ),

    CommandInfo(
        "exit",
        "exit",
        "System",
        "Terminate the application gracefully.",
        "exit",
    ),
)
