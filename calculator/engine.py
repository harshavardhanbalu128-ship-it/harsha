"""Calculator engine with history and chaining support."""

from calculator.basic import add, subtract, multiply, divide
from calculator.advanced import power, sqrt


class Calculator:
    """A calculator that maintains a running result and operation history."""

    def __init__(self) -> None:
        self._result: float = 0.0
        self._history: list[str] = []

    @property
    def result(self) -> float:
        """The current result."""
        return self._result

    @property
    def history(self) -> list[str]:
        """List of operations performed."""
        return list(self._history)

    def reset(self) -> "Calculator":
        """Reset the calculator to zero and clear history."""
        self._result = 0.0
        self._history.clear()
        return self

    def set(self, value: float) -> "Calculator":
        """Set the current result to a specific value."""
        self._result = value
        self._history.append(f"set {value}")
        return self

    def add(self, value: float) -> "Calculator":
        """Add value to the current result."""
        self._result = add(self._result, value)
        self._history.append(f"+ {value}")
        return self

    def subtract(self, value: float) -> "Calculator":
        """Subtract value from the current result."""
        self._result = subtract(self._result, value)
        self._history.append(f"- {value}")
        return self

    def multiply(self, value: float) -> "Calculator":
        """Multiply the current result by value."""
        self._result = multiply(self._result, value)
        self._history.append(f"* {value}")
        return self

    def divide(self, value: float) -> "Calculator":
        """Divide the current result by value."""
        self._result = divide(self._result, value)
        self._history.append(f"/ {value}")
        return self

    def power(self, exponent: float) -> "Calculator":
        """Raise the current result to the given exponent."""
        self._result = power(self._result, exponent)
        self._history.append(f"^ {exponent}")
        return self

    def sqrt(self) -> "Calculator":
        """Take the square root of the current result."""
        self._result = sqrt(self._result)
        self._history.append("sqrt")
        return self

    def undo(self) -> None:
        """Remove the last operation from history.

        Note: This only removes the history entry; it does not revert the result.
        """
        if not self._history:
            raise IndexError("No operations to undo")
        self._history.pop()

    def __repr__(self) -> str:
        return f"Calculator(result={self._result})"
