"""Session-aware randomized entertainment content."""

import random

from config.content_data import CONTENT_BANK


def get_random_content(
    category: str,
    content_bags: dict[str, list[str]],
    last_content: dict[str, str],
) -> str:
    """Select content without repeating within a cycle."""

    if category not in CONTENT_BANK:
        raise ValueError("Unsupported content category.")

    source = CONTENT_BANK[category]

    if not source:
        raise ValueError("Content collection is empty.")

    # Refill the bag when all entries have been used.
    if not content_bags.get(category):

        bag = list(source)

        random.shuffle(bag)

        previous = last_content.get(category)

        # Avoid repetition between consecutive cycles.
        if len(bag) > 1 and bag[-1] == previous:

            for index in range(len(bag) - 1):

                if bag[index] != previous:

                    bag[index], bag[-1] = (
                        bag[-1],
                        bag[index],
                    )

                    break

        content_bags[category] = bag

    # Remove the selected entry from the current cycle.
    selected = content_bags[category].pop()

    last_content[category] = selected

    return selected


def get_random_quote(
    content_bags: dict[str, list[str]],
    last_content: dict[str, str],
) -> str:
    """Return a non-repeating motivational quote."""

    return get_random_content(
        "quote",
        content_bags,
        last_content,
    )


def get_random_joke(
    content_bags: dict[str, list[str]],
    last_content: dict[str, str],
) -> str:
    """Return a non-repeating joke."""

    return get_random_content(
        "joke",
        content_bags,
        last_content,
    )


def get_random_fact(
    content_bags: dict[str, list[str]],
    last_content: dict[str, str],
) -> str:
    """Return a non-repeating interesting fact."""

    return get_random_content(
        "fact",
        content_bags,
        last_content,
    )


def get_favorite_category(
    usage: dict[str, int]
) -> str | None:
    """Identify the most frequently requested category."""

    counts = {
        category: usage.get(category, 0)
        for category in CONTENT_BANK
    }

    highest = max(counts.values(), default=0)

    if highest == 0:
        return None

    favorites = [
        category
        for category, count in counts.items()
        if count == highest
    ]

    # Do not invent a preference when categories are tied.
    if len(favorites) != 1:
        return None

    return favorites[0]