"""Unit conversion operations."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles.

    Raises:
        ValueError: If km is negative.
    """
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers.

    Raises:
        ValueError: If miles is negative.
    """
    if miles < 0:
        raise ValueError("Distance cannot be negative")
    return miles * 1.60934
