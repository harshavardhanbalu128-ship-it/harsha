"""Tests for calculator.statistics module."""

import pytest

from calculator.statistics import mean, median, mode, standard_deviation


class TestMean:
    def test_simple(self) -> None:
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self) -> None:
        assert mean([7]) == 7.0

    def test_floats(self) -> None:
        assert mean([1.5, 2.5]) == 2.0

    def test_negative_values(self) -> None:
        assert mean([-2, -4]) == -3.0

    def test_empty_list(self) -> None:
        with pytest.raises(ValueError, match="empty list"):
            mean([])


class TestMedian:
    def test_odd_count(self) -> None:
        assert median([3, 1, 2]) == 2

    def test_even_count(self) -> None:
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self) -> None:
        assert median([5]) == 5

    def test_already_sorted(self) -> None:
        assert median([1, 2, 3]) == 2

    def test_unsorted(self) -> None:
        assert median([5, 1, 3]) == 3

    def test_empty_list(self) -> None:
        with pytest.raises(ValueError, match="empty list"):
            median([])


class TestMode:
    def test_single_mode(self) -> None:
        assert mode([1, 2, 2, 3]) == 2

    def test_single_value(self) -> None:
        assert mode([5]) == 5

    def test_all_same(self) -> None:
        assert mode([3, 3, 3]) == 3

    def test_no_unique_mode(self) -> None:
        with pytest.raises(ValueError, match="No unique mode"):
            mode([1, 1, 2, 2])

    def test_empty_list(self) -> None:
        with pytest.raises(ValueError, match="empty list"):
            mode([])


class TestStandardDeviation:
    def test_uniform_values(self) -> None:
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_simple(self) -> None:
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert result == pytest.approx(2.0, abs=0.01)

    def test_single_value(self) -> None:
        assert standard_deviation([42]) == 0.0

    def test_two_values(self) -> None:
        assert standard_deviation([0, 10]) == 5.0

    def test_empty_list(self) -> None:
        with pytest.raises(ValueError, match="empty list"):
            standard_deviation([])
