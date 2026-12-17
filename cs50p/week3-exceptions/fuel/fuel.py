# fuel.py
"""
In a file called fuel.py, implement a program that prompts 
the user for a fraction, formatted as X/Y, wherein X is a 
non-negative integer and Y is a positive integer, and then 
outputs, as a percentage rounded to the nearest integer, 
how much fuel is in the tank. If, though, 1% or less 
remains, output E instead to indicate that the tank is 
essentially empty. And if 99% or more remains, output F 
instead to indicate that the tank is essentially full.
"""


def main() -> None:
    while True:
        try:
            prompt = input("Fraction: ")
            numerator, denominator = parse_fraction(prompt)

            percentage = round((numerator / denominator) * 100)

            if percentage <= 1:
                result: int | str = "E"
            elif percentage >= 99:
                result = "F"
            else:
                result = percentage

            if is_number(result):
                print(f"{result}%")
            else:
                print(result)
            break

        except (ValueError, ZeroDivisionError) as err:
            print(err)


def parse_fraction(prompt: str) -> tuple[int, int]:
    """
    Validate and convert a fraction string 'X/Y' into two integers.
    """
    if prompt.count("/") != 1:
        raise ValueError(
            "Expected a fraction with the following structure: 'X/Y' (e.g., 3/4)"
        )

    terms = prompt.split("/")
    raw_numerator = terms[0]
    raw_denominator = terms[1]

    try:
        numerator = int(raw_numerator)
        denominator = int(raw_denominator)
    except ValueError:
        raise ValueError(
            "Expected a fraction with integer terms (e.g., 5/7, 3/5, 1/4)"
        )

    if numerator < 0 or denominator < 0:
        raise ValueError(
            "Expected non-negative integers as terms in the fraction"
        )

    if denominator == 0:
        raise ZeroDivisionError(
            "Denominator can not be 0"
        )

    if numerator > denominator:
        raise ValueError(
            "Numerator must be lower or equal than denominator"
        )

    return (numerator, denominator)


def is_number(value: int | float | str) -> bool:
    """
    Return True if value is an int or float, False otherwise.
    """
    if isinstance(value, int):
        return True
    if isinstance(value, float):
        return True
    return False


if __name__ == "__main__":
    main()
