
"""Fixed parameters for neural computation demonstrations."""

DEFAULT_NEURON_WEIGHTS = (0.5, -0.3, 0.8)

DEFAULT_NEURON_BIAS = -1.0


LOGIC_GATE_PARAMETERS = {

    "and": {
        "weights": (1.0, 1.0),
        "bias": -1.5,
    },

    "or": {
        "weights": (1.0, 1.0),
        "bias": -0.5,
    },

    "not": {
        "weights": (-1.0,),
        "bias": 0.5,
    },

    "nand": {
        "weights": (-1.0, -1.0),
        "bias": 1.5,
    },

    "nor": {
        "weights": (-1.0, -1.0),
        "bias": 0.5,
    },
}
