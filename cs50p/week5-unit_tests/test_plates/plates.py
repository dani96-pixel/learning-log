# plates.py
"""
In plates.py, implement a program that prompts the user 
for a vanity plate and then output Valid if meets all of 
the requirements or Invalid if it does not. Assume that any 
letters in the user’s input will be uppercase. Structure 
your program per the below, wherein is_valid returns True 
if s meets all requirements and False if it does not. Assume 
that s will be a str. You’re welcome to implement additional 
functions for is_valid to call (e.g., one function per 
requirement).
"""


def main() -> None:
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s: str) -> bool:
    """
    Checks if the plate meets all criteria.
    Requires:
    1. Length 2-6.
    2. Starts with two letters.
    3. Only letters/numbers allowed.
    4. Numbers must be at the end.
    5. First number cannot be 0.
    """

    if not string_accepted_lenght(s):
        return False

    if not start_with_alpha(s):
        return False

    first_digit_index = check_vanity_numbers_acceptance(s)

    if first_digit_index is None:
        return False

    if first_digit_index != -1:
        if s[first_digit_index] == '0':
            return False

    return True


"""
-Start with two letters.
-Max 6 char and min 2.
-First number cannot be 0. Numbers at the end. 
-Only numbers and letters allowed.
"""


def is_letter(char: str) -> bool:
    """
    Checks if a single character is a letter.
    """
    return 'A' <= char <= 'Z'


def is_number(n: str) -> bool:
    """
    Checks if a single character is a digit.
    """
    return '0' <= n <= '9'


def start_with_alpha(s: str) -> bool:
    """
    Detects if the 2 first chars of a string are letters.
    """
    return is_letter(s[0]) and is_letter(s[1])


def string_accepted_lenght(s: str) -> bool:
    """
    Detects if the string is allowed or not 
    based on the number of characters
    """
    characters = len(s)
    return 2 <= characters <= 6


def check_vanity_numbers_acceptance(s: str) -> int | None:
    """
    Checks if the plate follows the L...L N...N structure 
    (Letters followed by Numbers).
    Returns the index of the first number found, or -1 if no numbers are found.
    Returns None if the structure or content is invalid (e.g., letters after numbers, or symbols).
    """
    first_digit_index = -1

    for i, char in enumerate(s):
        if is_number(char):
            if first_digit_index == -1:
                first_digit_index = i

    if first_digit_index == -1:
        for char in s:
            if not is_letter(char):
                return None
        return -1

    for i in range(first_digit_index):
        if not is_letter(s[i]):
            return None

    for i in range(first_digit_index, len(s)):
        if not is_number(s[i]):
            return None

    for char in s:
        if not (is_letter(char) or is_number(char)):
            return None

    return first_digit_index

if __name__ == "__main__":
    main()
