"""Advanced mathematical operations."""

import math


def power(base: float, exponent: float) -> float:
    """Return base raised to the power of exponent."""
    return math.pow(base, exponent)


def sqrt(value: float) -> float:
    """Return the square root of value.

    Raises:
        ValueError: If value is negative.
    """
    if value < 0:
        raise ValueError("Cannot compute square root of a negative number")
    return math.sqrt(value)


def factorial(n: int) -> int:
    """Return the factorial of n.

    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


def log(value: float, base: float = math.e) -> float:
    """Return the logarithm of value with the given base.

    Raises:
        ValueError: If value is non-positive or base is invalid.
    """
    if value <= 0:
        raise ValueError("Logarithm is only defined for positive numbers")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1")
    return math.log(value, base)
