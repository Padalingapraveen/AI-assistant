
"""Activation functions implemented from scratch."""

import math

from utils.validators import validate_number


def step_activation(value: float) -> int:
    """Return a binary output."""

    value = validate_number(value)

    return 1 if value > 0 else 0


def sigmoid_activation(value: float) -> float:
    """Compute sigmoid using a numerically stable formula."""

    value = validate_number(value)

    if value >= 0:

        return 1 / (1 + math.exp(-value))

    exponential = math.exp(value)

    return exponential / (1 + exponential)


def relu_activation(value: float) -> float:
    """Return zero for negative inputs."""

    value = validate_number(value)

    return max(0.0, value)


ACTIVATION_FUNCTIONS = {
    "step": step_activation,
    "sigmoid": sigmoid_activation,
    "relu": relu_activation,
}


def apply_activation(
    value: float,
    activation: str = "step",
) -> float | int:
    """Apply a supported activation function."""

    if not isinstance(activation, str):
        raise ValueError(
            "Activation must be a string."
        )

    activation = activation.strip().lower()

    if activation not in ACTIVATION_FUNCTIONS:

        raise ValueError(
            "Unsupported activation. "
            "Choose step, sigmoid or relu."
        )

    function = ACTIVATION_FUNCTIONS[activation]

    return function(value)
