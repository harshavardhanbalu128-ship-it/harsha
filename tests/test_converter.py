"""Tests for calculator.converter module."""

import pytest

from calculator.converter import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
)


class TestCelsiusToFahrenheit:
    def test_freezing_point(self) -> None:
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling_point(self) -> None:
        assert celsius_to_fahrenheit(100) == 212

    def test_negative(self) -> None:
        assert celsius_to_fahrenheit(-40) == -40

    def test_body_temp(self) -> None:
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6)


class TestFahrenheitToCelsius:
    def test_freezing_point(self) -> None:
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling_point(self) -> None:
        assert fahrenheit_to_celsius(212) == 100

    def test_negative(self) -> None:
        assert fahrenheit_to_celsius(-40) == -40

    def test_body_temp(self) -> None:
        assert fahrenheit_to_celsius(98.6) == pytest.approx(37)


class TestKmToMiles:
    def test_one_km(self) -> None:
        assert km_to_miles(1) == pytest.approx(0.621371)

    def test_zero(self) -> None:
        assert km_to_miles(0) == 0

    def test_large_value(self) -> None:
        assert km_to_miles(100) == pytest.approx(62.1371)

    def test_negative(self) -> None:
        with pytest.raises(ValueError, match="cannot be negative"):
            km_to_miles(-1)


class TestMilesToKm:
    def test_one_mile(self) -> None:
        assert miles_to_km(1) == pytest.approx(1.60934)

    def test_zero(self) -> None:
        assert miles_to_km(0) == 0

    def test_large_value(self) -> None:
        assert miles_to_km(100) == pytest.approx(160.934)

    def test_negative(self) -> None:
        with pytest.raises(ValueError, match="cannot be negative"):
            miles_to_km(-1)
