# response.py
"""Validate an email address using the validators library."""

import validators


def main() -> None:
    email = input("What's your email address? ")

    if validators.email(email):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
