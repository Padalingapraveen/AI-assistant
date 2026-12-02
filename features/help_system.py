
"""Searchable and categorized command documentation."""

from config.command_catalog import (
    COMMAND_CATALOG,
    CommandInfo,
)

from config.settings import HELP_CATEGORY_ORDER


def get_categories() -> tuple[str, ...]:
    """Return available help categories."""

    return HELP_CATEGORY_ORDER


def search_commands(query: str) -> tuple[CommandInfo, ...]:
    """Search command names, categories and descriptions."""

    if not isinstance(query, str):

        raise ValueError(
            "Help query must be a string."
        )

    query = query.strip().casefold()

    if not query:

        return COMMAND_CATALOG

    results = []

    for entry in COMMAND_CATALOG:

        searchable_text = " ".join((
            entry.intent,
            entry.command,
            entry.category,
            entry.description,
            entry.example,
        )).casefold()

        if query in searchable_text:

            results.append(entry)

    return tuple(results)


def format_command(entry: CommandInfo) -> str:
    """Format a command documentation entry."""

    return (
        f"  {entry.command}\n"
        f"    {entry.description}\n"
        f"    Example: {entry.example}"
    )


def build_help_menu(query: str = "") -> str:
    """Build a categorized help menu."""

    entries = search_commands(query)

    if not entries:

        return (
            f"No commands found for '{query}'.\n"
            "Type 'help' to view all commands."
        )

    lines = [
        "NEXORA AI — COMMAND DIRECTORY",
        "=" * 45,
    ]

    if query.strip():

        lines.append(
            f"Search results: {query.strip()}"
        )

    for category in get_categories():

        category_entries = [
            entry
            for entry in entries
            if entry.category == category
        ]

        if not category_entries:

            continue

        lines.append("")
        lines.append(category.upper())
        lines.append("-" * len(category))

        for entry in category_entries:

            lines.append(
                format_command(entry)
            )

    lines.extend([
        "",
        f"Commands displayed: {len(entries)}",
        "Use 'help <topic>' to search commands.",
        "Use 'explain' to inspect the last decision.",
    ])

    return "\n".join(lines)
