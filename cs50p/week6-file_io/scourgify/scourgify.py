# scourgify.py
"""Reformat a name,house CSV into first,last,house."""

import csv
import sys


def split_name(name: str) -> tuple[str, str]:
    """Split 'Last, First' into (first, last)."""
    last, first = name.split(", ")
    return first.strip(), last.strip()


def read_students(filename: str) -> list[dict[str, str]]:
    """Read student rows from a CSV file or exit on read failure."""
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"Could not read {filename}")


def write_students(students: list[dict[str, str]], filename: str) -> None:
    """Write reformatted student rows as first,last,house."""
    fieldnames = ["first", "last", "house"]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for student in students:
            first, last = split_name(student["name"])
            writer.writerow({
                "first": first,
                "last": last,
                "house": student["house"].strip(),
            })


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    students = read_students(input_file)
    write_students(students, output_file)


if __name__ == "__main__":
    main()
