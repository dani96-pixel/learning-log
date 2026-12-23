# lines.py
"""Count lines of code in a Python file, excluding comments and blank lines."""

import sys


def count_lines(lines: list[str]) -> int:
    """Return the number of non-blank, non-comment lines."""
    count = 0

    for line in lines:
        if line.strip() and not line.lstrip().startswith("#"):
            count += 1

    return count


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(count_lines(lines))


if __name__ == "__main__":
    main()
