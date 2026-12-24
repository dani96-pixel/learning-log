# shirt.py
"""Overlay shirt.png onto a resized and cropped image."""

import sys
from PIL import Image, ImageOps


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")

    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    if not input_file.lower().endswith((".jpg", ".jpeg", ".png")):
        sys.exit("Invalid input")

    elif not output_file.lower().endswith((".jpg", ".jpeg", ".png")):
        sys.exit("Invalid output")

    input_extension = input_file.rsplit(".", 1)[1].lower()
    output_extension = output_file.rsplit(".", 1)[1].lower()

    if input_extension != output_extension:
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(input_file)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")

    photo = ImageOps.fit(photo, shirt.size)
    photo.paste(shirt, (0, 0), shirt)
    photo.save(output_file)


if __name__ == "__main__":
    main()
