"""Tests for calculator.engine module."""

import pytest

from calculator.engine import Calculator


class TestCalculatorInit:
    def test_initial_result(self) -> None:
        calc = Calculator()
        assert calc.result == 0.0

    def test_initial_history(self) -> None:
        calc = Calculator()
        assert calc.history == []

    def test_repr(self) -> None:
        calc = Calculator()
        assert repr(calc) == "Calculator(result=0.0)"


class TestCalculatorSet:
    def test_set_value(self) -> None:
        calc = Calculator()
        calc.set(10)
        assert calc.result == 10

    def test_set_records_history(self) -> None:
        calc = Calculator()
        calc.set(10)
        assert calc.history == ["set 10"]


class TestCalculatorArithmetic:
    def test_add(self) -> None:
        calc = Calculator()
        calc.set(5).add(3)
        assert calc.result == 8

    def test_subtract(self) -> None:
        calc = Calculator()
        calc.set(10).subtract(4)
        assert calc.result == 6

    def test_multiply(self) -> None:
        calc = Calculator()
        calc.set(3).multiply(4)
        assert calc.result == 12

    def test_divide(self) -> None:
        calc = Calculator()
        calc.set(10).divide(2)
        assert calc.result == 5

    def test_divide_by_zero(self) -> None:
        calc = Calculator()
        calc.set(10)
        with pytest.raises(ZeroDivisionError):
            calc.divide(0)


class TestCalculatorAdvanced:
    def test_power(self) -> None:
        calc = Calculator()
        calc.set(2).power(3)
        assert calc.result == 8.0

    def test_sqrt(self) -> None:
        calc = Calculator()
        calc.set(16).sqrt()
        assert calc.result == 4.0

    def test_sqrt_negative(self) -> None:
        calc = Calculator()
        calc.set(-4)
        with pytest.raises(ValueError):
            calc.sqrt()


class TestCalculatorChaining:
    def test_chain_operations(self) -> None:
        calc = Calculator()
        calc.set(10).add(5).multiply(2).subtract(10)
        assert calc.result == 20

    def test_chain_history(self) -> None:
        calc = Calculator()
        calc.set(10).add(5).multiply(2)
        assert calc.history == ["set 10", "+ 5", "* 2"]


class TestCalculatorReset:
    def test_reset_clears_result(self) -> None:
        calc = Calculator()
        calc.set(100).add(50)
        calc.reset()
        assert calc.result == 0.0

    def test_reset_clears_history(self) -> None:
        calc = Calculator()
        calc.set(100).add(50)
        calc.reset()
        assert calc.history == []


class TestCalculatorUndo:
    def test_undo_removes_last_entry(self) -> None:
        calc = Calculator()
        calc.set(10).add(5)
        calc.undo()
        assert calc.history == ["set 10"]

    def test_undo_empty_history(self) -> None:
        calc = Calculator()
        with pytest.raises(IndexError, match="No operations to undo"):
            calc.undo()


class TestHistoryImmutability:
    def test_history_returns_copy(self) -> None:
        calc = Calculator()
        calc.set(10)
        history = calc.history
        history.append("fake")
        assert calc.history == ["set 10"]
