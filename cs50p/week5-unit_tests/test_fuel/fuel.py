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
            fraction: str = input("Fraction: ")
            percentage: int = convert(fraction)
            print(gauge(percentage))
            break
        except (ValueError, ZeroDivisionError):
            pass


def convert(fraction: str) -> int:
    if fraction.count("/") != 1:
        raise ValueError("Expected a fraction with the following structure: 'X/Y'")

    x_str: str
    y_str: str
    x_str, y_str = fraction.split("/")

    try:
        x: int = int(x_str)
        y: int = int(y_str)
    except ValueError:
        raise ValueError("X and Y must be integers")

    if y == 0:
        raise ZeroDivisionError("Denominator can not be 0")

    if x < 0 or y < 0:
        raise ValueError("X and Y must be non-negative")

    if x > y:
        raise ValueError("X must be less than or equal to Y")

    return round((x / y) * 100)


def gauge(percentage: int) -> str:
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()
