# adieu.py
"""
In a file called adieu.py, implement a program that prompts
the user for names, one per line, until the user inputs
control-d. Assume that the user will input at least one name.
Then bid adieu to those names, separating two names with one
and, three names with two commas and one and, and n names
with n - 1 commas and one and.
"""

import inflect


def main() -> None:
    engine = inflect.engine()
    names = get_names()
    print(f"Adieu, adieu, to {engine.join(names)}")


def get_names() -> list[str]:
    names = []

    while True:
        try:
            name = input("Name: ")
            names.append(name)
        except EOFError:
            print()
            return names


if __name__ == "__main__":
    main()
