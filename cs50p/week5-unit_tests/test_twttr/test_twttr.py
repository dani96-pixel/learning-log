# test_twttr
"""Unit tests for twttr.shorten."""


import pytest
from twttr import shorten


def test_upper_and_lower() -> None:
    assert shorten("twitter") == "twttr"
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("TwItTeR") == "TwtTR"


def test_without_vowels() -> None:
    assert shorten("rhythm") == "rhythm"
    assert shorten("1234") == "1234"
    assert shorten("") == ""
    assert shorten("AEIOUaeiou") == ""


def test_punctuation_and_spaces() -> None:
    assert shorten("What's up?") == "Wht's p?"
    assert shorten("Hello, World!") == "Hll, Wrld!"
    assert shorten("cs50, p!") == "cs50, p!"


def test_mixed_characters() -> None:
    assert shorten("CS50aE1") == "CS501"


def test_non_string_raises_type_error() -> None:
    for value in (2, 2.5, True):
        with pytest.raises(TypeError):
            shorten(value)
