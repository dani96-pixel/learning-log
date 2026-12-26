# seasons.py
"""Calculate a person's age in minutes and print it in English words.

The program accepts a birth date in YYYY-MM-DD format. For this exercise,
both the birth time and the current time are assumed to be midnight
"""

import sys
from datetime import date

import inflect

_INFLECT_ENGINE = inflect.engine()


def main() -> None:
    """Prompt for a birth date and print the elapsed time in minutes."""
    birth_date_input: str = input("Date of Birth: ").strip()

    try:
        birth_date: date = date.fromisoformat(birth_date_input)
    except ValueError:
        sys.exit("Invalid date")

    if birth_date.isoformat() != birth_date_input:
        sys.exit("Invalid date")

    current_date: date = date.today()
    days_since_birth: int = (current_date - birth_date).days

    if days_since_birth < 0:
        sys.exit("Invalid date")

    minutes_since_birth: int = days_since_birth * 24 * 60
    print(convert_to_words(minutes_since_birth))


def convert_to_words(minutes: int) -> str:
    """Convert minutes to English words, without 'and', followed by 'minutes'."""
    minutes_in_words = _INFLECT_ENGINE.number_to_words(minutes, andword="")
    return f"{minutes_in_words.capitalize()} minutes"


if __name__ == "__main__":
    main()
