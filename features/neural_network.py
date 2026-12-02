
"""Fixed-weight logic gates and multilayer network."""

from dataclasses import dataclass

from config.neural_rules import LOGIC_GATE_PARAMETERS

from features.perceptron import (
    NeuronResult,
    evaluate_neuron,
)


@dataclass(frozen=True)
class NetworkResult:

    inputs: tuple[int, ...]
    hidden_outputs: tuple[int, ...]
    hidden_neurons: tuple[NeuronResult, ...]
    output_neuron: NeuronResult
    output: int
    explanation: str


def validate_binary_input(value) -> int:
    """Accept only integer binary inputs."""

    if type(value) is not int:

        raise ValueError(
            "Logic inputs must be integers."
        )

    if value not in (0, 1):

        raise ValueError(
            "Logic inputs must be 0 or 1."
        )

    return value


def evaluate_logic_gate(
    gate: str,
    inputs: list | tuple,
) -> NeuronResult:
    """Evaluate a single-neuron logic gate."""

    if not isinstance(gate, str):

        raise ValueError(
            "Gate name must be a string."
        )

    gate = gate.strip().lower()

    if gate not in LOGIC_GATE_PARAMETERS:

        raise ValueError(
            "Unsupported logic gate."
        )

    if not isinstance(inputs, (list, tuple)):

        raise ValueError(
            "Inputs must be a list or tuple."
        )

    parameters = LOGIC_GATE_PARAMETERS[gate]

    weights = parameters["weights"]

    if len(inputs) != len(weights):

        raise ValueError(
            f"{gate.upper()} requires "
            f"{len(weights)} input(s)."
        )

    values = tuple(
        validate_binary_input(value)
        for value in inputs
    )

    return evaluate_neuron(
        inputs=values,

        weights=weights,

        bias=parameters["bias"],

        activation="step",
    )


def forward_xor(
    first: int,
    second: int,
) -> NetworkResult:
    """Perform forward propagation through an XOR network."""

    first = validate_binary_input(first)

    second = validate_binary_input(second)

    inputs = (first, second)

    # Hidden layer: two neurons

    hidden_or = evaluate_logic_gate(
        "or",
        inputs,
    )

    hidden_nand = evaluate_logic_gate(
        "nand",
        inputs,
    )

    hidden_outputs = (
        int(hidden_or.output),
        int(hidden_nand.output),
    )

    # Output layer: one neuron

    output_neuron = evaluate_logic_gate(
        "and",
        hidden_outputs,
    )

    output = int(output_neuron.output)

    explanation = (
        "MULTILAYER XOR NETWORK\n"

        f"Input layer: {inputs}\n\n"

        "Hidden neuron 1: OR\n"
        f"{hidden_or.explanation}\n\n"

        "Hidden neuron 2: NAND\n"
        f"{hidden_nand.explanation}\n\n"

        f"Hidden layer outputs: {hidden_outputs}\n\n"

        "Output neuron: AND\n"
        f"{output_neuron.explanation}\n\n"

        f"Final XOR output: {output}\n"

        "Method: Fixed-weight forward propagation. "
        "No training or backpropagation."
    )

    return NetworkResult(
        inputs=inputs,

        hidden_outputs=hidden_outputs,

        hidden_neurons=(
            hidden_or,
            hidden_nand,
        ),

        output_neuron=output_neuron,

        output=output,

        explanation=explanation,
    )
