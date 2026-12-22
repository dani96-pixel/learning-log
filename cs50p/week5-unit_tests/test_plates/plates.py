# plates.py
"""Vanity plate validator for CS50P."""


def main() -> None:
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s: str) -> bool:
    """Return True if s satisfies CS50P vanity plate rules."""
    if not has_valid_length(s):
        return False

    if not start_with_alpha(s):
        return False

    first_digit = find_first_digit(s)
    if first_digit == -1:
        for char in s:
            if not is_letter(char):
                return False
        return True

    if s[first_digit] == "0":
        return False

    for i in range(first_digit):
        if not is_letter(s[i]):
            return False

    for i in range(first_digit, len(s)):
        if not is_digit(s[i]):
            return False

    return True


def is_letter(char: str) -> bool:
    """Return True if char is an uppercase ASCII letter."""
    return "A" <= char <= "Z"


def is_digit(char: str) -> bool:
    """Return True if char is an ASCII digit."""
    return "0" <= char <= "9"


def start_with_alpha(s: str) -> bool:
    """Return True if the first two characters of s are letters."""
    return is_letter(s[0]) and is_letter(s[1])


def has_valid_length(s: str) -> bool:
    """Return True if s has between 2 and 6 characters."""
    return 2 <= len(s) <= 6


def find_first_digit(s: str) -> int:
    """Return the index of the first digit in s, or -1 if none exists."""
    for index, char in enumerate(s):
        if is_digit(char):
            return index
    return -1


if __name__ == "__main__":
    main()
