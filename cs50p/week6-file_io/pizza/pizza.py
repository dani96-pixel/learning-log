# pizza.py
"""Format a CSV price table as a grid using tabulate."""

import csv
import sys
import tabulate


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(tabulate.tabulate(rows, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()
