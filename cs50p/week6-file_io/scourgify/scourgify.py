# scourgify.py
"""
In a file called scourgify.py, implement a program that:

Expects the user to provide two command-line arguments:
the name of an existing CSV file to read as input, whose columns are assumed to be, in order, name and house, and
the name of a new CSV to write as output, whose columns should be, in order, first, last, and house.
Converts that input to that output, splitting each name into a first name and last name. Assume that each student will have both a first name and last name.
"""

import csv
import sys


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file: str = sys.argv[1]
    output_file: str = sys.argv[2]

    if not input_file.endswith(".csv") or not output_file.endswith(".csv"):
        sys.exit("One or both files are not a CSV file")

    students = read_and_extract(input_file)
    rewrite(students, output_file)


def read_and_extract(filename: str) -> list[dict]:
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"Could not read {filename}")


def rewrite(students: list[dict], filename: str) -> None:
    with open(filename, "w", newline="", encoding="utf-8") as file:
        cols = ["first", "last", "house"]
        writer = csv.DictWriter(file, fieldnames=cols)
        writer.writeheader()

        for student in students:
            last, first = student["name"].split(", ")
            writer.writerow({
                "first": first.strip(),
                "last": last.strip(),
                "house": student["house"].strip(),
            })


if __name__ == "__main__":
    main()

