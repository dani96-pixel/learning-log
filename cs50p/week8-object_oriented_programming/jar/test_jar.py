# test_jar.py
"""Tests for the jar class in jar.py."""

import pytest
from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    jar = Jar(20)
    assert jar.capacity == 20
    assert jar.size == 0

    with pytest.raises(ValueError):
        Jar(-1)
    with pytest.raises(ValueError):
        Jar(3.5)
    with pytest.raises(ValueError):
        Jar("12")
    with pytest.raises(ValueError):
        Jar(True)


def test_str():
    jar = Jar()
    assert str(jar) == ""

    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪"

    jar.withdraw(1)
    assert str(jar) == "🍪🍪"


def test_deposit():
    jar = Jar(12)
    jar.deposit(5)
    assert jar.size == 5

    jar.deposit(7)
    assert jar.size == 12

    with pytest.raises(ValueError):
        jar.deposit(1)
    with pytest.raises(ValueError):
        jar.deposit(-1)
    with pytest.raises(ValueError):
        jar.deposit(1.5)
    with pytest.raises(ValueError):
        jar.deposit(True)


def test_withdraw():
    jar = Jar()
    jar.deposit(8)

    jar.withdraw(3)
    assert jar.size == 5

    jar.withdraw(5)
    assert jar.size == 0

    with pytest.raises(ValueError):
        jar.withdraw(1)
    with pytest.raises(ValueError):
        jar.withdraw(-1)
    with pytest.raises(ValueError):
        jar.withdraw(1.5)
    with pytest.raises(ValueError):
        jar.withdraw(True)
