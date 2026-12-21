# bank.py
"""
In a file called bank.py, implement a program that prompts the 
user for a greeting. If the greeting starts with “hello”, 
output $0. If the greeting starts with an “h” (but not “hello”), 
output $20. Otherwise, output $100. 
Ignore any leading whitespace in the user’s greeting, and 
treat the user’s greeting case-insensitively.
"""


def main() -> None:
    greeting = input("Greeting: ").strip()
    reward = value(greeting)
    print(f"${reward}")


def value(greeting: str) -> int:
    normalized = greeting.lower()
    if normalized.startswith("hello"):
        return 0
    if normalized.startswith("h"):
        return 20
    return 100


if __name__ == "__main__":
    main()
