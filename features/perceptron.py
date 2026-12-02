
"""Reusable artificial neuron and perceptron engine."""

import math

from dataclasses import dataclass

from config.neural_rules import (
    DEFAULT_NEURON_WEIGHTS,
    DEFAULT_NEURON_BIAS,
)

from config.settings import (
    MIN_NEURON_INPUTS,
    MAX_NEURON_INPUTS,
    MAX_NEURAL_INPUT_VALUE,
    NEURAL_OUTPUT_PRECISION,
    DEFAULT_ACTIVATION,
)

from features.activation import apply_activation

from utils.validators import validate_number


@dataclass(frozen=True)
class NeuronResult:

    inputs: tuple[float, ...]
    weights: tuple[float, ...]
    bias: float
    contributions: tuple[float, ...]
    weighted_sum: float
    activation: str
    output: float | int
    explanation: str


def format_neural_number(value: float) -> str:
    """Format neural computation values."""

    if value == 0:
        return "0"

    return format(
        value,
        f".{NEURAL_OUTPUT_PRECISION}g",
    )


def validate_neural_value(value) -> float:
    """Validate a bounded finite numerical value."""

    number = validate_number(value)

    if abs(number) > MAX_NEURAL_INPUT_VALUE:

        raise ValueError(
            "Neural value exceeds the supported "
            f"limit of {MAX_NEURAL_INPUT_VALUE}."
        )

    return number


def evaluate_neuron(
    inputs: list | tuple,
    weights: list | tuple,
    bias: float,
    activation: str = DEFAULT_ACTIVATION,
) -> NeuronResult:
    """Evaluate a neuron using fixed parameters."""

    if not isinstance(inputs, (list, tuple)):
        raise ValueError(
            "Inputs must be a list or tuple."
        )

    if not isinstance(weights, (list, tuple)):
        raise ValueError(
            "Weights must be a list or tuple."
        )

    if not inputs:

        raise ValueError(
            "At least one input is required."
        )

    if len(inputs) != len(weights):

        raise ValueError(
            "Input and weight counts must match."
        )

    if len(inputs) > MAX_NEURON_INPUTS:

        raise ValueError(
            "Too many neuron inputs."
        )

    if not isinstance(activation, str):

        raise ValueError(
            "Activation must be a string."
        )

    activation = activation.strip().lower()

    input_values = tuple(
        validate_neural_value(value)
        for value in inputs
    )

    weight_values = tuple(
        validate_neural_value(value)
        for value in weights
    )

    bias_value = validate_neural_value(bias)

    contributions = tuple(
        value * weight
        for value, weight in zip(
            input_values,
            weight_values,
        )
    )

    weighted_sum = math.fsum(
        (*contributions, bias_value)
    )

    output = apply_activation(
        weighted_sum,
        activation,
    )

    steps = [
        "ARTIFICIAL NEURON COMPUTATION",
        "Weighted contributions:",
    ]

    for index, contribution in enumerate(
        contributions,
        start=1,
    ):

        value = input_values[index - 1]

        weight = weight_values[index - 1]

        steps.append(
            f"  x{index} * w{index} = "
            f"{format_neural_number(value)} * "
            f"{format_neural_number(weight)} = "
            f"{format_neural_number(contribution)}"
        )

    steps.extend([
        f"Bias: {format_neural_number(bias_value)}",

        "Weighted sum: "
        f"{format_neural_number(weighted_sum)}",

        f"Activation: {activation.title()}",

        f"Output: {format_neural_number(output)}",

        "Parameters are manually defined.",

        "Method: Forward computation "
        "without model training.",
    ])

    return NeuronResult(
        inputs=input_values,

        weights=weight_values,

        bias=bias_value,

        contributions=contributions,

        weighted_sum=weighted_sum,

        activation=activation,

        output=output,

        explanation="\n".join(steps),
    )


def perceptron_demo(
    inputs: list | tuple,
    activation: str = DEFAULT_ACTIVATION,
) -> NeuronResult:
    """Run the default educational perceptron."""

    if not isinstance(inputs, (list, tuple)):

        raise ValueError(
            "Inputs must be a list or tuple."
        )

    if not (
        MIN_NEURON_INPUTS
        <= len(inputs)
        <= MAX_NEURON_INPUTS
    ):

        raise ValueError(
            "Enter two or three numerical inputs."
        )

    weights = DEFAULT_NEURON_WEIGHTS[
        :len(inputs)
    ]

    return evaluate_neuron(
        inputs=inputs,

        weights=weights,

        bias=DEFAULT_NEURON_BIAS,

        activation=activation,
    )
