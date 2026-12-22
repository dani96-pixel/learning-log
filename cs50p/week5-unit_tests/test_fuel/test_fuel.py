# test_fuel.py
"""Unit tests for fuel.convert and fuel.gauge."""

import pytest

from fuel import convert, gauge


def test_convert_valid() -> None:
    fractions = [
        ("1/2", 50),
        ("1/4", 25),
        ("3/4", 75),
        ("1/1", 100),
        ("0/4", 0),
        ("99/100", 99),
        ("1/3", 33),
        ("2/3", 67),
        ("1/8", 12),
        ("3/8", 38),
    ]

    for fraction, expected in fractions:
        assert convert(fraction) == expected, fraction


def test_convert_invalid() -> None:
    fractions = [
        "cat/dog",
        "1.5/2",
        "1/2.5",
        "3/2",
        "-1/2",
        "1/-2",
        "1",
        "1/2/3",
        "/2",
        "1/",
    ]

    for fraction in fractions:
        with pytest.raises(ValueError):
            convert(fraction)

    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_gauge() -> None:
    percentages = [
        (0, "E"),
        (1, "E"),
        (2, "2%"),
        (50, "50%"),
        (98, "98%"),
        (99, "F"),
        (100, "F"),
    ]

    for percentage, expected in percentages:
        assert gauge(percentage) == expected, percentage
