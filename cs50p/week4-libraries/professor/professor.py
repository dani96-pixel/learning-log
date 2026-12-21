# professor.py
"""
In a file called professor.py, implement a program that:

Prompts the user for a level, n. If the user does not input
1, 2, or 3, the program should prompt again.
Randomly generates ten (10) math problems formatted as
X + Y = , wherein each of X and Y is a non-negative integer
with n digits. No need to support operations other than
addition (+).
Note: The order in which you generate x and y matters.
Your program should generate random numbers in x, y pairs
to simulate generating one math question at a time
(e.g., x0 with y0, x1 with y1, and so on).

Prompts the user to solve each of those problems. If an
answer is not correct (or not even a number), the program
should output EEE and prompt the user again, allowing the
user up to three tries in total for that problem. If the user
has still not answered correctly after three tries, the
program should output the correct answer.
The program should ultimately output the users score: the
number of correct answers out of 10.
"""

import random


def main() -> None:
    level = get_level()
    score = game_logic(level)
    print(f"Score: {score}")


def get_level() -> int:
    while True:
        try:
            user_input = input("Level: ").strip()
            number = int(user_input)

            if number < 1 or number > 3:
                print("Please type a level from 1 to 3")
                continue

            return number

        except ValueError:
            print("Please enter a positive integer from 1 to 3")


def generate_integer(level: int) -> int:
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError("Level must be  an integer from 1, 2, or 3")


def ask_problem(x: int, y: int) -> bool:
    answer = x + y
    wrongs = 0

    while wrongs < 3:
        try:
            user_try = int(input(f"{x} + {y} = ").strip())
            if user_try == answer:
                return True
        except ValueError:
            pass

        print("EEE")
        wrongs += 1

    print(f"{x} + {y} = {answer}")
    return False


def game_logic(level: int) -> int:
    score = 0

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        if ask_problem(x, y):
            score += 1

    return score


if __name__ == "__main__":
    main()
