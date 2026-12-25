# test_um.py
"""Tests for um.count."""

import pytest

from um import count


def test_count_standalone_word() -> None:
    assert count("um") == 1
    assert count("hello, um, world") == 1
    assert count("um?") == 1
    assert count("um...") == 1


def test_count_case_insensitive() -> None:
    assert count("Um, thanks for the album.") == 1
    assert count("UM um Um") == 3


def test_count_multiple_occurrences() -> None:
    assert count("Um, thanks, um...") == 2
    assert count("um, hello, um, world") == 2


def test_count_not_substrings() -> None:
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("community") == 0


def test_count_word_boundaries() -> None:
    assert count("(um) [um] {um}") == 3
    assert count("um_ um2 2um") == 0
    assert count("") == 0
