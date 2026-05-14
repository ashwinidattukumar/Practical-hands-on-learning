# tests/test_main.py — pytest will find and run all test_ functions
# Run locally with: pytest tests/ -v

import pytest
from main import add, subtract, multiply, divide, is_palindrome, celsius_to_fahrenheit


# ── Basic arithmetic ──────────────────────────────────────────

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 999) == 0


# ── Edge cases ────────────────────────────────────────────────

def test_divide_normal():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    # This test checks that our code raises the right error
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


# ── String logic ──────────────────────────────────────────────

def test_palindrome_true():
    assert is_palindrome("racecar") is True
    assert is_palindrome("A man a plan a canal Panama") is True


def test_palindrome_false():
    assert is_palindrome("hello") is False
    assert is_palindrome("DevOps") is False


# ── Parametrized test (one test, many inputs) ─────────────────

@pytest.mark.parametrize("celsius, expected", [
    (0,   32.0),
    (100, 212.0),
    (-40, -40.0),
    (37,  98.6),
])
def test_celsius_to_fahrenheit(celsius, expected):
    assert celsius_to_fahrenheit(celsius) == pytest.approx(expected, rel=1e-3)