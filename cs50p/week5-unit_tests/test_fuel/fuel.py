# fuel.py
"""Convert fuel fractions to percentages and format gauge readings."""


def main() -> None:
    while True:
        try:
            fraction = input("Fraction: ")
            percentage = convert(fraction)
            print(gauge(percentage))
            break
        except (ValueError, ZeroDivisionError):
            pass


def convert(fraction: str) -> int:
    if fraction.count("/") != 1:
        raise ValueError(
            "Expected a fraction with the following structure: 'X/Y'")

    x_str, y_str = fraction.split("/")

    try:
        x = int(x_str)
        y = int(y_str)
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
