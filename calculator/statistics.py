"""Statistical operations."""

import math
from collections import Counter


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of values.

    Raises:
        ValueError: If values is empty.
    """
    if not values:
        raise ValueError("Cannot compute mean of an empty list")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Return the median of values.

    Raises:
        ValueError: If values is empty.
    """
    if not values:
        raise ValueError("Cannot compute median of an empty list")
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2
    return sorted_values[mid]


def mode(values: list[float]) -> float:
    """Return the mode (most common value) of values.

    Raises:
        ValueError: If values is empty or no unique mode exists.
    """
    if not values:
        raise ValueError("Cannot compute mode of an empty list")
    counts = Counter(values)
    max_count = max(counts.values())
    modes = [v for v, c in counts.items() if c == max_count]
    if len(modes) > 1:
        raise ValueError("No unique mode; multiple values have the same highest frequency")
    return modes[0]


def standard_deviation(values: list[float]) -> float:
    """Return the population standard deviation of values.

    Raises:
        ValueError: If values is empty.
    """
    if not values:
        raise ValueError("Cannot compute standard deviation of an empty list")
    avg = mean(values)
    variance = sum((x - avg) ** 2 for x in values) / len(values)
    return math.sqrt(variance)
