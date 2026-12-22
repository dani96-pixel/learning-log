# bank.py
"""Determine the greeting reward based on its opening word."""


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
