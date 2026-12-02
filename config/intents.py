"""Centralized rule definitions for intent recognition."""

from config.settings import EXIT_COMMANDS


INTENTS = {

    "greeting": {
        "exact": (
            "hello",
            "hi",
            "hey",
            "good morning",
            "good evening",
            "good afternoon",
        ),

        "patterns": (
            r"(hello|hi|hey)( nexora( ai)?)?",
            r"good (morning|afternoon|evening)",
        ),

        "keywords": (),
    },

    "time": {
        "exact": (
            "time",
            "current time",
            "show time",
        ),

        "patterns": (
            r"what time is it",
            r"what is the (current )?time",
            r"(tell|show|give) me the (current )?time",
        ),

        "keywords": ("time", "clock"),
    },

    "date": {
        "exact": (
            "date",
            "today",
            "current date",
        ),

        "patterns": (
            r"what is (the |today's )?(current )?date",
            r"(tell|show|give) me the (current )?date",
            r"what day is it",
        ),

        "keywords": ("date", "calendar"),
    },

        "calculator": {
        "exact": (
            "calculate",
            "calculator",
        ),

        "patterns": (
            r"(calculate|calculator|compute|solve) .+",

            r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
            r"\s*[+\-*/]\s*"
            r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)",

            r"(what is )?.+ "
            r"(plus|minus|times|multiplied by|divided by) .+",

            r"what is [+-]?(?:\d+(?:\.\d*)?|\.\d+)"
            r"\s*[+\-*/]\s*"
            r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)",
        ),

        "keywords": (
            "calculate",
            "calculator",
            "compute",
            "arithmetic",
        ),
    },
    "quote": {
        "exact": (
            "quote",
            "motivation",
            "motivate me",
        ),

        "patterns": (
            r"(tell|give|show) me (a )?(motivational )?quote",
            r"i need (some )?motivation",
            r"inspire me",
        ),

        "keywords": (
            "quote",
            "motivation",
            "motivational",
            "inspire",
        ),
    },

    "joke": {
        "exact": (
            "joke",
            "tell me a joke",
        ),

        "patterns": (
            r"tell me (a |another )?joke",
            r"make me laugh",
            r"say something funny",
        ),

        "keywords": ("joke", "funny", "laugh"),
    },

    "fact": {
        "exact": (
            "fact",
            "random fact",
        ),

        "patterns": (
            r"(tell|give|show) me (a )?(random )?fact",
            r"teach me something interesting",
            r"tell me something interesting",
        ),

        "keywords": ("fact", "facts", "trivia"),
    },

        "game": {
        "exact": (
            "game",
            "play",
            "guessing game",
            "play easy",
            "play medium",
            "play hard",
        ),

        "patterns": (
            r"(let's )?play (a |the )?(guessing )?game",

            r"start (the )?(number )?guessing game",

            r"(play|start|game) "
            r"(easy|medium|hard)( game)?",

            r"(play|start) (a |the )?"
            r"(easy|medium|hard) (guessing )?game",
        ),

        "keywords": (
            "game",
            "guessing",
        ),
    },

    "recommendation": {
        "exact": (
            "recommend",
            "recommendation",
            "suggest activity",
        ),

        "patterns": (
            r"what should i do( now)?",
            r"recommend (me )?an activity",
            r"suggest (me )?an activity",
        ),

        "keywords": (
            "recommend",
            "recommendation",
            "activity",
        ),
    },

    "perceptron": {
        "exact": (
            "perceptron",
            "neuron",
            "dl demo",
        ),

        "patterns": (
            r"(show|run|start) (the )?perceptron( demo)?",
            r"(show|run|start) (the )?neuron( demo)?",
            r"deep learning demo",
        ),

        "keywords": (
            "perceptron",
            "neuron",
        ),
    },

    "explain": {
        "exact": (
            "explain",
            "why",
            "explain decision",
        ),

        "patterns": (
            r"explain (your |the )?(last )?decision",
            r"why did you (choose|select) that",
        ),

        "keywords": ("explain",),
    },
        "game_stats": {
        "exact": (
            "stats",
            "game stats",
            "game statistics",
            "my score",
        ),

        "patterns": (
            r"(show|tell|give) me (my )?game "
            r"(stats|statistics)",

            r"how many games have i won",

            r"what is my win rate",
        ),

        "keywords": (),
    },
    "help": {
        "exact": (
            "help",
            "commands",
            "menu",
        ),

        "patterns": (
            r"what can you do",
            r"(show|list) (me )?(all )?(the )?commands",
            r"how (can|do) i use (you|this)",
        ),

        "keywords": ("help", "commands"),
    },

    "exit": {
        "exact": EXIT_COMMANDS,

        "patterns": (
            r"(please )?(exit|quit)( nexora( ai)?)?",
            r"goodbye",
            r"see you later",
        ),

        # Exit must never trigger from a loose keyword.
        "keywords": (),
        
    },
}

# Phase 8 intelligence intents

INTENTS.update({

    "classification": {
        "exact": (
            "classify",
            "sentiment",
            "sentiment analysis",
        ),

        "patterns": (
            r"classify .+",
            r"sentiment .+",
            r"analyze sentiment .+",
        ),

        "keywords": (),
    },

    "decision_tree": {
        "exact": (
            "decision tree",
            "activity decision",
        ),

        "patterns": (
            r"decision tree .+",
            r"activity decision .+",
        ),

        "keywords": (),
    },

    "personalized_recommendation": {
        "exact": (
            "personalized recommendation",
            "recommend for me",
            "suggest based on my preferences",
        ),

        "patterns": (
            r"recommend based on my preferences",
            r"give me a personalized recommendation",
        ),

        "keywords": (),
    },

    "ai_learning": {
        "exact": (
            "ai concepts",
            "ml concepts",
            "ai lab",
            "learn ai",
            "learn ml",
        ),

        "patterns": (
            r"learn .+",
        ),

        "keywords": (),
    },

})

# Phase 9 Deep Learning Laboratory

INTENTS.update({

    "perceptron": {

        "exact": (
            "perceptron",
            "neuron",
            "dl demo",
            "deep learning demo",
        ),

        "patterns": (
            r"(show|run|start) (the )?perceptron( demo)?",

            r"(show|run|start) (the )?neuron( demo)?",

            r"(perceptron|neuron) .+",
        ),

        "keywords": (
            "perceptron",
            "neuron",
        ),
    },

    "logic_gate": {

        "exact": (
            "logic",
            "logic gates",
        ),

        "patterns": (
            r"logic .+",
            r"logic gate .+",
        ),

        "keywords": (),
    },

    "neural_network": {

        "exact": (
            "network",
            "neural network",
            "xor network",
        ),

        "patterns": (
            r"network .+",
            r"neural network .+",
            r"xor network .+",
        ),

        "keywords": (),
    },

})
# Phase 10 System Integration

INTENTS.update({

    "about": {

        "exact": (
            "about",
            "about nexora",
            "system info",
        ),

        "patterns": (
            r"about nexora ai",
            r"tell me about yourself",
        ),

        "keywords": (),
    },

    "version": {

        "exact": (
            "version",
            "app version",
        ),

        "patterns": (
            r"what is your version",
            r"show (the )?(app )?version",
        ),

        "keywords": (),
    },

    "diagnostics": {

        "exact": (
            "diagnostics",
            "system check",
            "health check",
        ),

        "patterns": (
            r"run (system )?diagnostics",
            r"check system health",
        ),

        "keywords": (),
    },

})


# Extend help without removing existing rules.

INTENTS["help"]["patterns"] = (

    *INTENTS["help"]["patterns"],

    r"help .+",

)