# game.py
"""
In a file called game.py, implement a program that:

	- Prompts the user for a level, 𝑛. If the user does not input a positive integer, the program should prompt again.
	- Randomly generates an integer between 1 and 𝑛, inclusive, using the random module.
	- Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
	- If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
	- If the guess is larger than that integer, the program should output Too large! and prompt the user again.
	- If the guess is the same as that integer, the program should output Just right! and exit.
"""

import random

def main() -> None:
    level = get_positive_number("Level: ")
    if level is None:
        return None

    machine_choice = random.randint(1, level)

    while True:
        attempt = get_positive_number("Guess: ")
        if attempt is None:
            return None

        if attempt == machine_choice:
            print("Just right!")
            return None
        elif attempt < machine_choice:
            print("Too small!")
        else:
            print("Too large!")

def get_positive_number(prompt: str) -> int | None:
    while True:
        try:
            user_input = input(prompt)
            number = int(user_input)

            if number < 1:
                raise ValueError

            return number

        except ValueError:
            print("Type a positive integer please, try again")

        except EOFError:
            print("\nExciting")
            return None

if __name__ == "__main__":
    main()
