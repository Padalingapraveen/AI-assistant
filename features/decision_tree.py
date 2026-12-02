
"""Educational rule-based decision tree."""

from dataclasses import dataclass

from config.settings import (
    MIN_ACTIVITY_RATING,
    MAX_ACTIVITY_RATING,
    LOW_ENERGY_THRESHOLD,
    HIGH_WORKLOAD_THRESHOLD,
)


@dataclass(frozen=True)
class DecisionTreeResult:

    activity: str
    energy: int
    workload: int
    decision_path: tuple[str, ...]
    explanation: str


def validate_rating(
    value: int,
    name: str,
) -> int:
    """Validate an integer activity rating."""

    if type(value) is not int:
        raise ValueError(
            f"{name} must be an integer."
        )

    if not (
        MIN_ACTIVITY_RATING
        <= value
        <= MAX_ACTIVITY_RATING
    ):
        raise ValueError(
            f"{name} must be between "
            f"{MIN_ACTIVITY_RATING} and "
            f"{MAX_ACTIVITY_RATING}."
        )

    return value


def evaluate_decision_tree(
    energy: int,
    workload: int,
) -> DecisionTreeResult:
    """Traverse a manually defined decision tree."""

    energy = validate_rating(energy, "Energy")

    workload = validate_rating(
        workload, "Workload"
    )

    path = []

    # Root node
    if energy < LOW_ENERGY_THRESHOLD:

        path.append(
            f"Energy {energy} < "
            f"{LOW_ENERGY_THRESHOLD}: True"
        )

        activity = "Rest and recharge"

    else:

        path.append(
            f"Energy {energy} < "
            f"{LOW_ENERGY_THRESHOLD}: False"
        )

        # Internal decision node
        if workload >= HIGH_WORKLOAD_THRESHOLD:

            path.append(
                f"Workload {workload} >= "
                f"{HIGH_WORKLOAD_THRESHOLD}: True"
            )

            activity = "Prioritize important tasks"

        else:

            path.append(
                f"Workload {workload} >= "
                f"{HIGH_WORKLOAD_THRESHOLD}: False"
            )

            activity = "Learn a new skill"

    # Leaf node
    path.append(f"Leaf: {activity}")

    explanation = (
        f"Input features: Energy={energy}, "
        f"Workload={workload}\n"
        "Decision path:\n"
        + "\n".join(
            f"  {step}" for step in path
        )
        + "\nMethod: Manually defined decision tree."
    )

    return DecisionTreeResult(
        activity=activity,
        energy=energy,
        workload=workload,
        decision_path=tuple(path),
        explanation=explanation,
    )
