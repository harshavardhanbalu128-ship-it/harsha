"""Tests for calculator.advanced module."""

import math

import pytest

from calculator.advanced import power, sqrt, factorial, log


class TestPower:
    def test_positive_exponent(self) -> None:
        assert power(2, 3) == 8.0

    def test_zero_exponent(self) -> None:
        assert power(5, 0) == 1.0

    def test_negative_exponent(self) -> None:
        assert power(2, -1) == 0.5

    def test_fractional_exponent(self) -> None:
        assert power(4, 0.5) == pytest.approx(2.0)

    def test_zero_base(self) -> None:
        assert power(0, 5) == 0.0


class TestSqrt:
    def test_perfect_square(self) -> None:
        assert sqrt(16) == 4.0

    def test_non_perfect_square(self) -> None:
        assert sqrt(2) == pytest.approx(math.sqrt(2))

    def test_zero(self) -> None:
        assert sqrt(0) == 0.0

    def test_negative_value(self) -> None:
        with pytest.raises(ValueError, match="Cannot compute square root of a negative number"):
            sqrt(-1)


class TestFactorial:
    def test_zero(self) -> None:
        assert factorial(0) == 1

    def test_positive(self) -> None:
        assert factorial(5) == 120

    def test_one(self) -> None:
        assert factorial(1) == 1

    def test_negative(self) -> None:
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)

    def test_non_integer(self) -> None:
        with pytest.raises(TypeError, match="only defined for integers"):
            factorial(3.5)  # type: ignore[arg-type]


class TestLog:
    def test_natural_log(self) -> None:
        assert log(math.e) == pytest.approx(1.0)

    def test_base_10(self) -> None:
        assert log(100, 10) == pytest.approx(2.0)

    def test_base_2(self) -> None:
        assert log(8, 2) == pytest.approx(3.0)

    def test_zero_value(self) -> None:
        with pytest.raises(ValueError, match="only defined for positive"):
            log(0)

    def test_negative_value(self) -> None:
        with pytest.raises(ValueError, match="only defined for positive"):
            log(-5)

    def test_invalid_base_zero(self) -> None:
        with pytest.raises(ValueError, match="base must be positive"):
            log(10, 0)

    def test_invalid_base_one(self) -> None:
        with pytest.raises(ValueError, match="base must be positive"):
            log(10, 1)

    def test_negative_base(self) -> None:
        with pytest.raises(ValueError, match="base must be positive"):
            log(10, -2)
