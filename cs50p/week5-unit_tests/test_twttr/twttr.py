# twttr.py (for test_twttr.py)
"""
In a file called twttr.py, reimplement Setting up my twttr from Problem Set 2, restructuring your code per the below, wherein shorten expects a str as input and returns that same str but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

def main():
    ...


def shorten(word):
    ...


if __name__ == "__main__":
    main()
Then, in a file called test_twttr.py, implement one or more functions that collectively test your implementation of shorten thoroughly, each of whose names should begin with test_ so that you can execute your tests with:
"""


def main() -> None:
    user_input = input("Input: ")
    result = shorten(user_input)
    print(f"Output: {result}")


def shorten(word: str) -> str:
    if not isinstance(word, str):
        raise TypeError("Expected a string (Text)")
    result = ''
    for char in word:
        if not is_vowel(char):
            result += char
    return result


def is_vowel(char: str) -> bool:
    """Determine whether a single character is an ASCII vowel."""
    return char.lower() in "aeiou"


if __name__ == "__main__":
    main()
