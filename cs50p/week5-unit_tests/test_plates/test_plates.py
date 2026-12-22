# test_plates.py
"""Unit tests for plates.is_valid."""

from plates import is_valid


def test_valid_plates() -> None:
    plates = ["CS", "AAA", "CS50", "ABC123", "AA1234", "AB12"]

    for plate in plates:
        assert is_valid(plate), plate


def test_length() -> None:
    invalid_plates = ["A", "ABCDEFG", "1234567"]
    valid_plates = ["AB", "ABCDEF"]

    for plate in invalid_plates:
        assert not is_valid(plate), plate

    for plate in valid_plates:
        assert is_valid(plate), plate


def test_start_with_two_letters() -> None:
    plates = ["1ABC", "A1", "1A", "123"]

    for plate in plates:
        assert not is_valid(plate), plate


def test_alphanumeric() -> None:
    plates = ["AB-12", "AB 12", "AB!", "AB@12"]

    for plate in plates:
        assert not is_valid(plate), plate


def test_numbers_at_end() -> None:
    invalid_plates = ["AB1C", "AB12C", "A1B"]

    for plate in invalid_plates:
        assert not is_valid(plate), plate


def test_first_number() -> None:
    invalid_plates = ["CS05", "CS0", "AA000"]
    valid_plates = ["CS50", "AA100", "AB1", "AB10"]

    for plate in invalid_plates:
        assert not is_valid(plate), plate

    for plate in valid_plates:
        assert is_valid(plate), plate
