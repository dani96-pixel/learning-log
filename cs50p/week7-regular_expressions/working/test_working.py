# test_working.py
"""Tests for working.convert."""

import pytest

from working import convert


def test_convert_with_minutes() -> None:
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10:30 PM to 8:15 AM") == "22:30 to 08:15"


def test_convert_without_minutes() -> None:
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"


def test_convert_mixed_formats() -> None:
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:30 PM") == "09:00 to 17:30"


def test_convert_noon_and_midnight() -> None:
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("12:00 PM to 12:00 AM") == "12:00 to 00:00"


def test_convert_invalid_times() -> None:
    invalid_inputs = [
        "13:00 PM to 5:00 PM",
        "0:30 AM to 5:00 PM",
        "9:60 AM to 5:00 PM",
        "9:00 AM to 12:60 PM",
        "9 AM - 5 PM",
        "09:00 AM - 17:00 PM",
        "9:00 am to 5:00 pm",
        "9:00AM to 5:00PM",
        "9:00 AM to 5:00 PM extra",
        "9:00 AM to 5:00",
    ]

    for hours in invalid_inputs:
        with pytest.raises(ValueError):
            convert(hours)
