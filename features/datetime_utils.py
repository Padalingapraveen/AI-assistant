"""Provide offline date and time utilities."""

from datetime import datetime

from config.settings import (
    DATE_FORMAT,
    TIME_FORMAT_12,
    TIME_FORMAT_24,
)


def get_current_date(
    current_time: datetime | None = None
) -> str:
    """Return the current date in a readable format."""

    now = current_time if current_time is not None else datetime.now()

    return now.strftime(DATE_FORMAT)


def get_current_time(
    use_24_hour: bool = False,
    current_time: datetime | None = None
) -> str:
    """Return the current local system time."""

    now = current_time if current_time is not None else datetime.now()

    time_format = (
        TIME_FORMAT_24
        if use_24_hour
        else TIME_FORMAT_12
    )

    return now.strftime(time_format)


def get_day_name(
    current_time: datetime | None = None
) -> str:
    """Return the current weekday."""

    now = current_time if current_time is not None else datetime.now()

    return now.strftime("%A")