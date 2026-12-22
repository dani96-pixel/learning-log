# test_bank.py
"""Unit tests for bank.value."""

from bank import value


def test_hello() -> None:
    greetings = ["hello", "Hello", "HELLO", "hello there", "hello!", "helloo"]

    for greeting in greetings:
        assert value(greeting) == 0, greeting


def test_h() -> None:
    greetings = ["hi", "hey", "How are you?", "hell", "hel", "he", "h", "Hola"]

    for greeting in greetings:
        assert value(greeting) == 20, greeting


def test_other() -> None:
    greetings = ["good morning", "goodbye", "", "123", "well hello there"]

    for greeting in greetings:
        assert value(greeting) == 100, greeting
