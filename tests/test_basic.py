"""Tests for calculator.basic module."""

import pytest

from calculator.basic import add, subtract, multiply, divide


class TestAdd:
    def test_positive_numbers(self) -> None:
        assert add(2, 3) == 5

    def test_negative_numbers(self) -> None:
        assert add(-2, -3) == -5

    def test_mixed_sign(self) -> None:
        assert add(-2, 3) == 1

    def test_zero(self) -> None:
        assert add(0, 0) == 0

    def test_floats(self) -> None:
        assert add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_positive_numbers(self) -> None:
        assert subtract(5, 3) == 2

    def test_negative_result(self) -> None:
        assert subtract(3, 5) == -2

    def test_zero(self) -> None:
        assert subtract(5, 5) == 0

    def test_floats(self) -> None:
        assert subtract(5.5, 2.5) == 3.0


class TestMultiply:
    def test_positive_numbers(self) -> None:
        assert multiply(3, 4) == 12

    def test_by_zero(self) -> None:
        assert multiply(5, 0) == 0

    def test_negative_numbers(self) -> None:
        assert multiply(-3, -4) == 12

    def test_mixed_sign(self) -> None:
        assert multiply(-3, 4) == -12

    def test_floats(self) -> None:
        assert multiply(2.5, 4) == 10.0


class TestDivide:
    def test_even_division(self) -> None:
        assert divide(10, 2) == 5

    def test_float_result(self) -> None:
        assert divide(7, 2) == 3.5

    def test_negative_dividend(self) -> None:
        assert divide(-10, 2) == -5

    def test_negative_divisor(self) -> None:
        assert divide(10, -2) == -5

    def test_divide_by_zero(self) -> None:
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_zero_divided(self) -> None:
        assert divide(0, 5) == 0
