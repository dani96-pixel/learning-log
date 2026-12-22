# test_plates.py

from plates import is_valid


def test_valid_plates():
    plates = ["CS", "AAA", "CS50", "ABC123", "AA1234", "AB12"]

    for plate in plates:
        assert is_valid(plate) ==  True


def test_length():
    invalid_plates = ["A", "ABCDEFG", "1234567"]
    valid_plates = ["AB", "ABCDEF"]

    for plate in invalid_plates:
        assert is_valid(plate) == False

    for plate in valid_plates:
        assert is_valid(plate) ==  True


def test_start_with_two_letters():
    plates = ["1ABC", "A1", "1A", "123", "A"]

    for plate in plates:
        assert is_valid(plate) == False


def test_alphanumeric():
    plates = ["AB-12", "AB 12", "AB!", "AB@12"]

    for plate in plates:
        assert is_valid(plate) == False


def test_numbers_at_end():
    invalid_plates = ["AB1C", "AB12C", "A1B"]

    for plate in invalid_plates:
        assert is_valid(plate) == False


def test_first_number():
    invalid_plates = ["CS05", "CS0", "AA000"]
    valid_plates = ["CS50", "AA100", "AB1", "AB10"]

    for plate in invalid_plates:
        assert is_valid(plate) == False

    for plate in valid_plates:
        assert is_valid(plate) ==  True

