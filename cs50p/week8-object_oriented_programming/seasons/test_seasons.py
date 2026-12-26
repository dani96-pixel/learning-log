# test_seasons.py
"""Tests for the seasons module"""

from seasons import convert_to_words


def test_convert_to_words() -> None:
    assert convert_to_words(0) == "Zero minutes"
    assert convert_to_words(1) == "One minutes"
    assert convert_to_words(1440) == "One thousand, four hundred forty minutes"
    assert (
        convert_to_words(525600)
        == "Five hundred twenty-five thousand, six hundred minutes"
    )
    assert (
        convert_to_words(1051200)
        == "One million, fifty-one thousand, two hundred minutes"
    )
