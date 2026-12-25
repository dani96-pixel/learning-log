# test_numbers.py
"""Unit tests for numb3rs.validate."""

from numb3rs import validate


def test_valid_addresses() -> None:
    assert validate("0.0.0.0") is True
    assert validate("127.0.0.1") is True
    assert validate("255.255.255.255") is True


def test_out_of_range_octets() -> None:
    assert validate("256.0.0.1") is False
    assert validate("1.256.0.1") is False
    assert validate("1.2.256.1") is False
    assert validate("1.2.3.256") is False
    assert validate("1.2.3.1000") is False


def test_leading_zeros_rejected() -> None:
    assert validate("192.168.001.1") is False
    assert validate("01.2.3.4") is False
    assert validate("00.0.0.0") is False


def test_malformed_inputs() -> None:
    assert validate("") is False
    assert validate("cat") is False
    assert validate("1.2.3") is False
    assert validate("1.2.3.4.5") is False
    assert validate("1..2.3") is False
    assert validate(" 1.2.3.4") is False
    assert validate("1.2.3.4 ") is False


def test_non_string_inputs() -> None:
    assert validate("1.2.3.a") is False
