# scourgify.py
"""
In a file called scourgify.py, implement a program that:

Expects the user to provide two command-line arguments:
the name of an existing CSV file to read as input, whose columns are assumed to be, in order, name and house, and
the name of a new CSV to write as output, whose columns should be, in order, first, last, and house.
Converts that input to that output, splitting each name into a first name and last name. Assume that each student will have both a first name and last name.
"""

import sys
import csv

cli_argv: int = len(sys.argv)


def main() -> None:
    if cli_argv < 3:
        sys.exit("Too few command-line arguments")

    elif cli_argv > 3:
        sys.exit("Too many command-line arguments")

    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(rows)


if __name__ == "__main__":
    main()
