# working.py
"""Convert working hours from 12-hour format to 24-hour format."""

import re


def main() -> None:
    print(convert(input("Hours: ")))


def convert(s: str) -> str:
    """Convert a 12-hour time range to 24-hour format."""
    match = re.fullmatch(
        r"(1[0-2]|[1-9])(?::([0-5][0-9]))? (AM|PM) to "
        r"(1[0-2]|[1-9])(?::([0-5][0-9]))? (AM|PM)",
        s,
    )

    if match is None:
        raise ValueError

    start_hour, start_minute, start_period, end_hour, end_minute, end_period = (
        match.group(1),
        match.group(2),
        match.group(3),
        match.group(4),
        match.group(5),
        match.group(6),
    )

    def to_24_hour(hour: str, minute: str | None, period: str) -> str:
        """Convert one validated 12-hour time to HH:MM."""
        hour_number = int(hour)

        if period == "AM":
            hour_number = 0 if hour_number == 12 else hour_number
        elif hour_number != 12:
            hour_number += 12

        return f"{hour_number:02d}:{minute or '00'}"

    start = to_24_hour(start_hour, start_minute, start_period)
    end = to_24_hour(end_hour, end_minute, end_period)

    return f"{start} to {end}"


if __name__ == "__main__":
    main()
