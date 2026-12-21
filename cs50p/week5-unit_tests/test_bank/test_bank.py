# test_bank.py

from bank import value


def test_hello():
    greetings = ["hello", "Hello", "HELLO", "hello there", "hello!", "helloo"]

    for greeting in greetings:
        assert value(greeting) == 0


def test_h():
    greetings = ["hi", "hey", "How are you?", "hell", "hel", "he", "h", "Hola"]

    for greeting in greetings:
        assert value(greeting) == 20


def test_other():
    greetings = ["good morning", "goodbye", "", "123"]

    for greeting in greetings:
        assert value(greeting) == 100

