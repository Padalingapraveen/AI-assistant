
"""Application and runtime information."""

import platform

from config.settings import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION,
    APP_MODE,
    APP_ENGINE,
    APP_DEVELOPMENT_STAGE,
)


def get_system_info() -> dict:
    """Return non-sensitive application information."""

    return {

        "name": APP_NAME,

        "version": APP_VERSION,

        "description": APP_DESCRIPTION,

        "mode": APP_MODE,

        "engine": APP_ENGINE,

        "development_stage": APP_DEVELOPMENT_STAGE,

        "python_version": platform.python_version(),

        "operating_system": platform.system(),

        "external_dependencies": 0,

        "network_required": False,

        "persistent_storage": False,

        "model_training": False,
    }


def build_about_message() -> str:
    """Generate application information."""

    info = get_system_info()

    return (
        f"{info['name']} v{info['version']}\n"
        f"{info['description']}\n\n"

        f"Execution mode: {info['mode']}\n"

        f"Intelligence engine: {info['engine']}\n"

        f"Python version: {info['python_version']}\n"

        f"Operating system: {info['operating_system']}\n"

        f"Development stage: "
        f"{info['development_stage']}\n\n"

        "CAPABILITIES\n"

        "  Personalized session memory\n"

        "  Hybrid intent recognition\n"

        "  Contextual command processing\n"

        "  Safe arithmetic computation\n"

        "  Entertainment and interactive games\n"

        "  Explainable AI and ML demonstrations\n"

        "  Artificial neuron computation\n"

        "  Multilayer neural network demonstration\n\n"

        "DESIGN PRINCIPLES\n"

        "  Offline execution\n"

        "  Python standard library only\n"

        "  Transparent rule-based decisions\n"

        "  Temporary in-memory session data\n"

        "  No trained machine learning models"
    )


def build_version_message() -> str:
    """Return the application version."""

    return f"{APP_NAME} v{APP_VERSION}"
