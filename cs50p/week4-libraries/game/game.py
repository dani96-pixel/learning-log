# game.py
"""
In a file called game.py, implement a program that:

    - Prompts the user for a level, n. If the user does not input a positive
      integer, the program should prompt again.
    - Randomly generates an integer between 1 and n, inclusive, using the
      random module.
    - Prompts the user to guess that integer. If the guess is not a positive
      integer, the program should prompt the user again.
    - If the guess is smaller than that integer, the program should output
      Too small! and prompt the user again.
    - If the guess is larger than that integer, the program should output
      Too large! and prompt the user again.
    - If the guess is the same as that integer, the program should output
      Just right! and exit.
"""

import random


def main() -> None:
    level = get_positive_number("Level: ")
    secret_number = random.randint(1, level)

    while True:
        guess = get_positive_number("Guess: ")

        if guess < secret_number:
            print("Too small!")
        elif guess > secret_number:
            print("Too large!")
        else:
            print("Just right!")
            return


def get_positive_number(prompt: str) -> int:
    while True:
        try:
            user_input = input(prompt).strip()
            number = int(user_input)

            if number < 1:
                print("Must be at least 1, try again")
                continue

            return number

        except ValueError:
            print("Please enter a whole number, try again")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\nExiting")
