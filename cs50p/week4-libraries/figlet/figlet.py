# figlet.py
"""
In a file called figlet.py, implement a program that:

Expects zero or two command-line arguments:
Zero if the user would like to output text in a random font.
Two if the user would like to output text in a specific font,
in which case the first of the two should be -f or --font,
and the second of the two should be the name of the font.
Prompts the user for a str of text.
Outputs that text in the desired font.
If the user provides two command-line arguments and the first
is not -f or --font or the second is not the name of a font,
the program should exit via sys.exit with an error message.
"""

import random
import sys
from pyfiglet import Figlet


def main() -> None:
    figlet = Figlet()
    fonts = figlet.getFonts()

    if len(sys.argv) == 3:
        if sys.argv[1] not in ("-f", "--font"):
            sys.exit("Invalid Usage")
        if sys.argv[2] not in fonts:
            sys.exit("Invalid Usage")
        font = sys.argv[2]
    elif len(sys.argv) == 1:
        font = random.choice(fonts)
    else:
        sys.exit("Invalid Usage")

    figlet.setFont(font=font)

    user_input = input("Input: ")
    print(f"Output:\n{figlet.renderText(user_input)}")


if __name__ == "__main__":
    main()
