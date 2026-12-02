"""Route recognized intents to appropriate handlers."""

from core.session import Session
from core.response import Response
from core.intent_engine import IntentResult, detect_intent
import re

from datetime import datetime
from config.settings import (
    SUPPORTED_ACTIVATIONS,
    DEFAULT_ACTIVATION,
)

from features.perceptron import (
    perceptron_demo,
    format_neural_number,
)

from features.neural_network import (
    evaluate_logic_gate,
    forward_xor,
)
from features.greetings import (
    build_greeting,
    build_farewell,
    get_greeting_period,
)

from features.datetime_utils import (
    get_current_date,
    get_current_time,
    get_day_name,
)

from features.calculator import (
    solve_expression,
    format_number,
)
from config.settings import (
    DEFAULT_GAME_DIFFICULTY,
    GAME_DIFFICULTIES,
)

from features.content import (
    get_random_quote,
    get_random_joke,
    get_random_fact,
    get_favorite_category,
)

from features.game import (
    create_game,
    parse_guess,
    evaluate_guess,
    cancel_game,
)
from features.recommendation import (
    recommend_activity,
    recommend_personalized,
)

from features.classifier import classify_text

from features.decision_tree import (
    evaluate_decision_tree,
)

from features.ai_concepts import (
    list_ai_concepts,
    explain_concept,
)
from features.help_system import build_help_menu

from features.system_info import (
    get_system_info,
    build_about_message,
    build_version_message,
)

from core.diagnostics import (
    run_diagnostics,
    build_diagnostics_message,
)
def handle_greeting(
    result: IntentResult,
    session: Session
) -> Response:
    """Generate a personalized, time-aware greeting."""

    now = datetime.now()

    period = get_greeting_period(now.hour)

    return Response(
        message=build_greeting(
            session.user_name,
            current_time=now,
        ),
        intent="greeting",
        explanation=(
            f"Current hour: {now.hour}. "
            f"Matched greeting period: {period}."
        ),
        metadata={
            "greeting_period": period,
        },
    )

def handle_exit(
    result: IntentResult,
    session: Session,
) -> Response:
    """Safely terminate the current session."""

    if session.has_active_game():

        handle_game_cancel(session)

    session.clear_pending_context()

    session.end_session()

    return Response(
        message=build_farewell(session.user_name),
        intent="exit",
        should_exit=True,
    )

def handle_explain(
    result: IntentResult,
    session: Session
) -> Response:
    """Explain the previous recognition decision."""

    if not session.last_explanation:

        return Response(
            message=(
                "There is no previous decision "
                "to explain yet."
            ),
            intent="explain",
            success=False,
        )

    return Response(
        message=(
            "Here is my previous decision:\n"
            f"{session.last_explanation}"
        ),
        intent="explain",
    )


def handle_help(
        
    result: IntentResult,
    session: Session,
) -> Response:
    """Display available assistant commands."""

    message = (
        "Available commands:\n\n"

        "CORE UTILITIES\n"
        "  hello       - Personalized greeting\n"
        "  date        - Current date\n"
        "  time        - Current time\n"
        "  calculate   - Secure arithmetic\n\n"

        "CALCULATOR EXAMPLES\n"
        "  calculate 12 + 8\n"
        "  25 * 4\n"
        "  what is 50 divided by 2\n\n"

        "ENTERTAINMENT\n"
        "  quote       - Motivational quote\n"
        "  joke        - Random joke\n"
        "  fact        - Interesting fact\n\n"

        "GAMES\n"
        "  game        - Start guessing game\n"
        "  play easy   - Easy difficulty\n"
        "  play medium - Medium difficulty\n"
        "  play hard   - Hard difficulty\n"
        "  game stats  - Game performance\n"
        "  cancel      - Cancel game or clarification\n"
        "  restart     - Restart active game\n\n"

        "CONTEXTUAL INTELLIGENCE\n"
        "  multiply that by 2\n"
        "  divide that by 5\n"
        "  add 10 to that\n"
        "  subtract 5 from that\n"
        "  another one\n"
        "  what is my name\n"
        "  session stats\n"
        "  clear context\n"
        "  yes / no    - Confirm or reject suggestions\n\n"
        
        "AI AND ML LABORATORY\n"
        "  recommend - Time-aware activity\n"
        "  personalized recommendation\n"
        "  classify I love learning\n"
        "  decision tree 6 8\n"
        "  ai concepts - List learning topics\n"
        "  learn machine learning\n"
        "  learn explainable ai\n\n"

        "DEEP LEARNING LABORATORY\n"
        "  perceptron - Neuron demonstration\n"
        "  perceptron 2 1 3\n"
        "  neuron step 2 1 3\n"
        "  neuron sigmoid 2 1 3\n"
        "  neuron relu -2 1 3\n"
        "  logic gates - Logic gate laboratory\n"
        "  logic and 1 0\n"
        "  logic not 1\n"
        "  logic xor 1 0\n"
        "  network 1 0 - Multilayer network\n\n"
                
        "\nSYSTEM INFORMATION\n"
        "  about - Application information\n"
        "  version - Application version\n"
        "  diagnostics - System configuration check\n"
        "  help <topic> - Search command documentation\n"
        "SYSTEM\n"
        "  explain     - Explain previous decision\n"
        "  help        - Display this menu\n"
        "  exit        - Close the assistant\n\n"

       
    )
    command = result.normalized_input

    if command.startswith("help "):

        query = command[5:].strip()

        return Response(
            message=build_help_menu(query),

            intent="help",

            metadata={
                "query": query,
            },
        )
    return Response(
        message=message,
        intent="help",
    )


def handle_unknown(
    result: IntentResult,
    session: Session
) -> Response:
    """Handle unknown commands and typo suggestions."""

    if result.suggestion:

        message = (
            "I'm not sure I understood that. "
            f"Did you mean '{result.suggestion}'? "
            "Please enter the suggested command."
        )

    else:

        message = (
            "I'm not sure I understood that. "
            "Type 'help' to see what I can do."
        )

    return Response(
        message=message,
        intent="unknown",
        success=False,
    )


def handle_ambiguous(
    result: IntentResult,
    session: Session
) -> Response:
    """Request clarification for competing intents."""

    options = ", ".join(
        candidate.intent
        for candidate in result.candidates
    )

    return Response(
        message=(
            "I detected multiple possible commands: "
            f"{options}. "
            "Please enter one command at a time."
        ),
        intent="ambiguous",
        success=False,
    )


def handle_pending_feature(
    result: IntentResult,
    session: Session
) -> Response:
    """Acknowledge a recognized but unfinished feature."""

    return Response(
        message=(
            f"I recognized your '{result.intent}' request, "
            f"{session.user_name}. "
            "This feature is under development."
        ),
        intent=result.intent,
        success=False,
        metadata={
            "status": "not_implemented"
        },
    )

def handle_date(
    result: IntentResult,
    session: Session
) -> Response:
    """Return the current local date."""

    now = datetime.now()

    if result.normalized_input == "what day is it":

        value = get_day_name(now)

        message = (
            f"{session.user_name}, today is {value}."
        )

    else:

        value = get_current_date(now)

        message = (
            f"{session.user_name}, today's date is {value}."
        )

    return Response(
        message=message,
        intent="date",
        explanation=(
            "Retrieved the current date from "
            "the local system clock."
        ),
        metadata={
            "date": now.date().isoformat(),
            "formatted_value": value,
        },
    )
def handle_time(
    result: IntentResult,
    session: Session
) -> Response:
    """Return the current local system time."""

    use_24_hour = bool(
        re.search(
            r"\b24[- ]hour\b",
            result.normalized_input,
        )
    )

    now = datetime.now()

    value = get_current_time(
        use_24_hour=use_24_hour,
        current_time=now,
    )

    return Response(
        message=(
            f"{session.user_name}, "
            f"the current time is {value}."
        ),
        intent="time",
        explanation=(
            "Retrieved the local system time "
            f"using {'24' if use_24_hour else '12'}-hour format."
        ),
        metadata={
            "time": value,
            "format": (
                "24-hour"
                if use_24_hour
                else "12-hour"
            ),
        },
    )
def handle_calculator(
    result: IntentResult,
    session: Session
) -> Response:
    """Perform secure arithmetic and store the result."""

    command = result.normalized_input

    if command in ("calculate", "calculator"):

        return Response(
            message=(
                "Enter an expression such as:\n"
                "  calculate 12 + 8\n"
                "  25 * 4\n"
                "  what is 50 divided by 2"
            ),
            intent="calculator",
            metadata={
                "status": "awaiting_expression",
            },
        )

    try:

        calculation = solve_expression(command)

    except ValueError as error:

        return Response(
            message=f"Calculation error: {error}",
            intent="calculator",
            success=False,
            explanation=(
                "Arithmetic validation rejected the input: "
                f"{error}"
            ),
        )

    # Store only successful calculation results.
    session.last_calculation_result = calculation.result

    return Response(
        message=(
            f"{calculation.expression} = "
            f"{format_number(calculation.result)}"
        ),
        intent="calculator",
        explanation=calculation.explanation,
        metadata={
            "left_operand": calculation.left,
            "operator": calculation.operator,
            "right_operand": calculation.right,
            "result": calculation.result,
        },
    )
def handle_game(
    result: IntentResult,
    session: Session,
) -> Response:
    """Start a new interactive guessing game."""

    if session.has_active_game():

        return Response(
            message=(
                "A game is already running. "
                "Enter a guess or type 'cancel'."
            ),
            intent="game",
            success=False,
        )

    difficulty = DEFAULT_GAME_DIFFICULTY

    words = result.normalized_input.split()

    for word in words:

        if word in GAME_DIFFICULTIES:

            difficulty = word

            break

    game = create_game(difficulty)

    session.active_game = game

    session.game_stats.games_played += 1

    return Response(
        message=(
            f"Let's play, {session.user_name}!\n"
            f"Difficulty: {game.difficulty.title()}\n"
            f"Guess a number between "
            f"{game.minimum} and {game.maximum}.\n"
            f"You have {game.max_attempts} attempts.\n"
            "Type 'cancel' to stop or 'restart' to restart."
        ),
        intent="game",
        explanation=(
            f"Initialized the {difficulty} game mode "
            "using a randomly generated secret number."
        ),
        metadata={
            "difficulty": difficulty,
            "minimum": game.minimum,
            "maximum": game.maximum,
            "attempts_remaining": game.attempts_remaining,
            "status": "active",
        },
    )
def handle_game_guess(
    command: str,
    session: Session,
) -> Response:
    """Process a guess in the active game."""

    game = session.active_game

    if game is None or game.status != "active":

        return Response(
            message="No active game. Type 'game' to start.",
            intent="game_guess",
            success=False,
        )

    try:

        guess = parse_guess(command)

    except ValueError as error:

        return Response(
            message=(
                f"{error} "
                "Type 'cancel' to stop the game."
            ),
            intent="game_guess",
            success=False,
        )

    previous_attempts = game.attempts_used

    outcome = evaluate_guess(
        game,
        guess,
    )

    stats = session.game_stats

    # Count only accepted guesses.
    stats.total_guesses += (
        game.attempts_used - previous_attempts
    )

    if outcome.status == "won":

        stats.games_won += 1

        if (
            stats.best_attempts is None
            or game.attempts_used < stats.best_attempts
        ):

            stats.best_attempts = game.attempts_used

    elif outcome.status == "lost":

        stats.games_lost += 1

    return Response(
        message=outcome.message,
        intent="game_guess",
        success=outcome.success,
        explanation=(
            "Evaluated the guess using range validation, "
            "duplicate detection, comparison rules "
            "and attempt management."
        ),
        metadata={
            "status": outcome.status,
            "attempts_remaining": outcome.attempts_remaining,
        },
    )
def handle_game_cancel(
    session: Session,
) -> Response:
    """Cancel the current game safely."""

    game = session.active_game

    if game is None or not cancel_game(game):

        return Response(
            message="There is no active game to cancel.",
            intent="game_cancel",
            success=False,
        )

    session.game_stats.games_cancelled += 1

    return Response(
        message=(
            "Game cancelled. "
            "Type 'game' whenever you want to play again."
        ),
        intent="game_cancel",
        explanation="The user cancelled the active game.",
    )


def handle_game_restart(
    session: Session,
) -> Response:
    """Restart the game using the same difficulty."""

    if not session.has_active_game():

        return Response(
            message="No active game. Type 'game' to start.",
            intent="game_restart",
            success=False,
        )

    difficulty = session.active_game.difficulty

    handle_game_cancel(session)

    result = detect_intent(f"play {difficulty}")

    response = handle_game(
        result,
        session,
    )

    response.intent = "game_restart"

    response.message = (
        f"Game restarted!\n{response.message}"
    )

    return response

def handle_game_stats(
    result: IntentResult,
    session: Session,
) -> Response:
    """Display current session game statistics."""

    stats = session.game_stats

    best = (
        str(stats.best_attempts)
        if stats.best_attempts is not None
        else "Not available"
    )

    message = (
        f"{session.user_name}'s game statistics:\n"
        f"Games played: {stats.games_played}\n"
        f"Games won: {stats.games_won}\n"
        f"Games lost: {stats.games_lost}\n"
        f"Games cancelled: {stats.games_cancelled}\n"
        f"Total valid guesses: {stats.total_guesses}\n"
        f"Win rate: {stats.win_rate:.1f}%\n"
        f"Best winning attempts: {best}"
    )

    return Response(
        message=message,
        intent="game_stats",
        explanation=(
            "Calculated game statistics from "
            "temporary session memory. "
            "Win rate excludes cancelled games."
        ),
        metadata={
            "games_played": stats.games_played,
            "games_won": stats.games_won,
            "games_lost": stats.games_lost,
            "games_cancelled": stats.games_cancelled,
            "win_rate": stats.win_rate,
        },
    )
CONTENT_HANDLERS = {
    "quote": get_random_quote,
    "joke": get_random_joke,
    "fact": get_random_fact,
}


def handle_content(
    result: IntentResult,
    session: Session,
) -> Response:
    """Generate session-aware entertainment content."""

    category = result.intent

    generator = CONTENT_HANDLERS[category]

    try:

        content = generator(
            session.content_bags,
            session.last_content,
        )

    except ValueError as error:

        return Response(
            message=str(error),
            intent=category,
            success=False,
        )

    session.record_content_usage(category)
    session.last_content_category = category
    favorite = get_favorite_category(
        session.content_usage
    )

    if favorite is not None:

        session.set_preference(
            "favorite_content",
            favorite,
        )

    else:

        session.preferences.pop(
            "favorite_content",
            None,
        )

    labels = {
        "quote": "Motivation",
        "joke": "Joke",
        "fact": "Did you know",
    }

    return Response(
        message=(
            f"{labels[category]}: {content}"
        ),
        intent=category,
        explanation=(
            f"Selected content from the '{category}' "
            "shuffle bag without repeating entries "
            "within the current cycle."
        ),
        metadata={
            "category": category,
            "content": content,
            "favorite_category": favorite,
            "remaining_content": len(
                session.content_bags[category]
            ),
        },
    )

def handle_recommendation(
    result: IntentResult,
    session: Session,
) -> Response:
    """Generate a time-aware recommendation."""

    recommendation = recommend_activity()

    return Response(
        message=(
            f"{session.user_name}, "
            f"{recommendation.activity}"
        ),

        intent="recommendation",

        explanation=recommendation.explanation,

        metadata={
            "category": recommendation.category,
            "activity": recommendation.activity,
            "method": "time_based",
        },
    )


def handle_personalized_recommendation(
    result: IntentResult,
    session: Session,
) -> Response:
    """Recommend using observed content preferences."""

    recommendation = recommend_personalized(
        session.content_usage
    )

    message = (
        f"{session.user_name}, "
        f"{recommendation.activity}"
    )

    if recommendation.suggested_command:

        message += (
            "\nTry: "
            f"{recommendation.suggested_command}"
        )

    return Response(
        message=message,

        intent="personalized_recommendation",

        explanation=recommendation.explanation,

        metadata={
            "category": recommendation.category,
            "activity": recommendation.activity,
            "suggested_command": (
                recommendation.suggested_command
            ),
        },
    )


def handle_classification(
    result: IntentResult,
    session: Session,
) -> Response:
    """Execute weighted text classification."""

    command = result.normalized_input

    if command in (
        "classify",
        "sentiment",
        "sentiment analysis",
    ):

        return Response(
            message=(
                "Enter a sentence to classify.\n"
                "Example: classify I love learning"
            ),

            intent="classification",

            metadata={
                "status": "awaiting_text",
            },
        )

    text = re.sub(
        r"^(?:classify|analyze sentiment|sentiment)\s+",
        "",
        command,
        count=1,
    ).strip()

    try:

        classification = classify_text(text)

    except ValueError as error:

        return Response(
            message=f"Classification error: {error}",

            intent="classification",

            success=False,
        )

    return Response(
        message=(
            f"Classification: "
            f"{classification.label.upper()}\n"
            f"Weighted score: "
            f"{classification.score:+d}\n"
            f"Positive features: "
            f"{', '.join(classification.positive_features) or 'None'}\n"
            f"Negative features: "
            f"{', '.join(classification.negative_features) or 'None'}"
        ),

        intent="classification",

        explanation=classification.explanation,

        metadata={
            "label": classification.label,
            "score": classification.score,
            "tokens": classification.tokens,
            "feature_weights": (
                classification.feature_weights
            ),
        },
    )


def handle_decision_tree(
    result: IntentResult,
    session: Session,
) -> Response:
    """Execute the educational decision tree."""

    command = result.normalized_input

    if command in (
        "decision tree",
        "activity decision",
    ):

        return Response(
            message=(
                "Enter your energy and workload "
                "ratings between 1 and 10.\n"
                "Example: decision tree 6 8"
            ),

            intent="decision_tree",

            metadata={
                "status": "awaiting_ratings",
            },
        )

    match = re.fullmatch(
        r"(?:decision tree|activity decision)"
        r"\s+([+-]?\d+)\s+([+-]?\d+)",
        command,
    )

    if match is None:

        return Response(
            message=(
                "Invalid input. Use two integers "
                "between 1 and 10.\n"
                "Example: decision tree 6 8"
            ),

            intent="decision_tree",

            success=False,
        )

    try:

        energy = int(match.group(1))

        workload = int(match.group(2))

        decision = evaluate_decision_tree(
            energy,
            workload,
        )

    except ValueError as error:

        return Response(
            message=f"Decision tree error: {error}",

            intent="decision_tree",

            success=False,
        )

    return Response(
        message=(
            f"Recommended activity: "
            f"{decision.activity}\n"
            "Decision path:\n"
            + "\n".join(decision.decision_path)
        ),

        intent="decision_tree",

        explanation=decision.explanation,

        metadata={
            "activity": decision.activity,
            "energy": decision.energy,
            "workload": decision.workload,
            "decision_path": decision.decision_path,
        },
    )


def handle_ai_learning(
    result: IntentResult,
    session: Session,
) -> Response:
    """Display educational AI and ML concepts."""

    command = result.normalized_input

    if command in (
        "ai concepts",
        "ml concepts",
        "ai lab",
    ):

        return Response(
            message=list_ai_concepts(),

            intent="ai_learning",
        )

    concept = re.sub(
        r"^learn\s+",
        "",
        command,
        count=1,
    )

    try:

        explanation = explain_concept(concept)

    except ValueError as error:

        return Response(
            message=str(error),

            intent="ai_learning",

            success=False,
        )

    return Response(
        message=explanation,

        intent="ai_learning",

        explanation=(
            f"Retrieved educational information "
            f"for the concept '{concept}' "
            "from the offline knowledge base."
        ),
    )


def handle_perceptron(
    result: IntentResult,
    session: Session,
) -> Response:
    """Execute an educational artificial neuron."""

    command = result.normalized_input

    match = re.fullmatch(
        r"(?:perceptron|neuron)\s+(.+)",
        command,
    )

    if match is None:

        return Response(
            message=(
                "DEEP LEARNING LABORATORY\n"
                "Enter two or three numerical inputs.\n\n"
                "Examples:\n"
                "  perceptron 2 1 3\n"
                "  neuron step 2 1 3\n"
                "  neuron sigmoid 2 1 3\n"
                "  neuron relu -2 1 3"
            ),

            intent="perceptron",

            metadata={
                "status": "awaiting_inputs",
            },
        )

    arguments = match.group(1).split()

    activation = DEFAULT_ACTIVATION

    if arguments[0] in SUPPORTED_ACTIVATIONS:

        activation = arguments.pop(0)

    try:

        computation = perceptron_demo(
            arguments,
            activation,
        )

    except ValueError as error:

        return Response(
            message=f"Neuron error: {error}",

            intent="perceptron",

            success=False,
        )

    return Response(
        message=(
            "ARTIFICIAL NEURON RESULT\n"

            f"Inputs: {computation.inputs}\n"

            f"Weights: {computation.weights}\n"

            f"Bias: {computation.bias}\n"

            "Weighted sum: "
            f"{format_neural_number(computation.weighted_sum)}\n"

            f"Activation: {computation.activation.title()}\n"

            "Output: "
            f"{format_neural_number(computation.output)}\n"

            "Type 'explain' for the full calculation."
        ),

        intent="perceptron",

        explanation=computation.explanation,

        metadata={
            "inputs": computation.inputs,

            "weights": computation.weights,

            "bias": computation.bias,

            "contributions": computation.contributions,

            "weighted_sum": computation.weighted_sum,

            "activation": computation.activation,

            "output": computation.output,
        },
    )


def handle_logic_gate(
    result: IntentResult,
    session: Session,
) -> Response:
    """Execute a logic gate demonstration."""

    command = result.normalized_input

    if command in ("logic", "logic gates"):

        return Response(
            message=(
                "LOGIC GATE LABORATORY\n"
                "Available gates:\n"
                "  AND, OR, NOT, NAND, NOR, XOR\n\n"
                "Examples:\n"
                "  logic and 1 0\n"
                "  logic not 1\n"
                "  logic xor 1 0"
            ),

            intent="logic_gate",

            metadata={
                "status": "awaiting_gate",
            },
        )

    match = re.fullmatch(
        r"logic(?: gate)?\s+(\w+)(?:\s+(.*))?",
        command,
    )

    if match is None:

        return Response(
            message="Invalid logic gate command.",

            intent="logic_gate",

            success=False,
        )

    gate = match.group(1)

    arguments = (match.group(2) or "").split()

    try:

        if not arguments:

            raise ValueError(
                "Provide binary inputs."
            )

        if any(
            value not in ("0", "1")
            for value in arguments
        ):

            raise ValueError(
                "Logic inputs must be 0 or 1."
            )

        inputs = tuple(
            int(value)
            for value in arguments
        )

        if gate == "xor":

            if len(inputs) != 2:

                raise ValueError(
                    "XOR requires two inputs."
                )

            computation = forward_xor(*inputs)

        else:

            computation = evaluate_logic_gate(
                gate,
                inputs,
            )

    except ValueError as error:

        return Response(
            message=f"Logic gate error: {error}",

            intent="logic_gate",

            success=False,
        )

    input_text = ", ".join(
        str(value)
        for value in inputs
    )

    return Response(
        message=(
            f"{gate.upper()}({input_text}) = "
            f"{computation.output}\n"
            "Type 'explain' to see the computation."
        ),

        intent="logic_gate",

        explanation=computation.explanation,

        metadata={
            "gate": gate,

            "inputs": inputs,

            "output": computation.output,
        },
    )


def handle_neural_network(
    result: IntentResult,
    session: Session,
) -> Response:
    """Execute a multilayer XOR forward pass."""

    command = result.normalized_input

    if command in (
        "network",
        "neural network",
        "xor network",
    ):

        return Response(
            message=(
                "MULTILAYER NEURAL NETWORK\n"
                "Enter two binary inputs.\n"
                "Example: network 1 0"
            ),

            intent="neural_network",

            metadata={
                "status": "awaiting_inputs",
            },
        )

    match = re.fullmatch(
        r"(?:network|neural network|xor network)"
        r"\s+([01])\s+([01])",
        command,
    )

    if match is None:

        return Response(
            message=(
                "Invalid network inputs. "
                "Enter two binary values.\n"
                "Example: network 1 0"
            ),

            intent="neural_network",

            success=False,
        )

    first = int(match.group(1))

    second = int(match.group(2))

    computation = forward_xor(first, second)

    return Response(
        message=(
            "MULTILAYER XOR NETWORK\n"

            f"Input layer: {computation.inputs}\n"

            "Hidden neuron OR: "
            f"{computation.hidden_outputs[0]}\n"

            "Hidden neuron NAND: "
            f"{computation.hidden_outputs[1]}\n"

            "Output neuron AND: "
            f"{computation.output}\n"

            f"Final XOR output: {computation.output}\n"

            "Type 'explain' for the complete forward pass."
        ),

        intent="neural_network",

        explanation=computation.explanation,

        metadata={
            "inputs": computation.inputs,

            "hidden_outputs": computation.hidden_outputs,

            "output": computation.output,

            "architecture": (2, 2, 1),
        },
    )

def handle_about(
    result: IntentResult,
    session: Session,
) -> Response:

    return Response(
        message=build_about_message(),

        intent="about",

        explanation=(
            "Retrieved application configuration "
            "and non-sensitive runtime information."
        ),

        metadata=get_system_info(),
    )


def handle_version(
    result: IntentResult,
    session: Session,
) -> Response:

    info = get_system_info()

    return Response(
        message=build_version_message(),

        intent="version",

        explanation=(
            "Retrieved the configured "
            "application version."
        ),

        metadata={
            "version": info["version"],
        },
    )


def handle_diagnostics(
    result: IntentResult,
    session: Session,
) -> Response:

    checks = run_diagnostics(HANDLERS)

    passed = sum(
        check.passed
        for check in checks
    )

    healthy = (
        bool(checks)
        and passed == len(checks)
    )

    return Response(
        message=build_diagnostics_message(checks),

        intent="diagnostics",

        success=healthy,

        explanation=(
            "Executed read-only configuration "
            "and neural computation checks."
        ),

        metadata={

            "healthy": healthy,

            "passed_checks": passed,

            "total_checks": len(checks),

            "checks": [
                {
                    "name": check.name,
                    "passed": check.passed,
                    "details": check.details,
                }
                for check in checks
            ],
        },
    )

# Map implemented intents to their handler functions.
HANDLERS = {
    "greeting": handle_greeting,
    "date": handle_date,
    "time": handle_time,
    "calculator": handle_calculator,

    "quote": handle_content,
    "joke": handle_content,
    "fact": handle_content,

    "game": handle_game,
    "game_stats": handle_game_stats,

    # Phase 8 intelligence features
    "recommendation": handle_recommendation,

    "personalized_recommendation":
        handle_personalized_recommendation,

    "classification": handle_classification,

    "decision_tree": handle_decision_tree,

    "ai_learning": handle_ai_learning,

        # Phase 9 Deep Learning Laboratory

    "perceptron": handle_perceptron,

    "logic_gate": handle_logic_gate,

    "neural_network": handle_neural_network,
         "about": handle_about,

    "version": handle_version,

    "diagnostics": handle_diagnostics,
    # System handlers
    "exit": handle_exit,
    "explain": handle_explain,
    "help": handle_help,
    "unknown": handle_unknown,
    "ambiguous": handle_ambiguous,
}

def route_command(
    result: IntentResult,
    session: Session
) -> Response:
    """Execute and explain a recognized command."""

    handler = HANDLERS.get(
        result.intent,
        handle_pending_feature,
    )

    response = handler(result, session)

    feature_explanation = response.explanation

    if feature_explanation:

        response.explanation = (
            f"{result.explanation}\n\n"
            f"{feature_explanation}"
        )

    else:

        response.explanation = result.explanation

    response.metadata.update({
        "intent_score": result.score,
        "matching_method": result.method,
        "matched_rule": result.matched_rule,
    })

    return response