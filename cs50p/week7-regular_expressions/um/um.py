# um.py
"""Count occurrences of the word "um" in a line of text."""

import re


def main() -> None:
    print(count(input("Text: ")))


def count(s: str) -> int:
    """Return the number of standalone, case-insensitive occurrences of "um"."""
    return len(re.findall(r"\bum\b", s, re.IGNORECASE))


if __name__ == "__main__":
    main()
