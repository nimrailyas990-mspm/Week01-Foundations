import pytest

from agentic_app.tools.calculator import (
    CalculatorError,
    add,
    calculate,
    divide,
    multiply,
    subtract,
)


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_divide_by_zero_raises():
    with pytest.raises(CalculatorError, match="divide by zero"):
        divide(1, 0)


@pytest.mark.parametrize("bad", ["2", None, True, [1]])
def test_non_numbers_rejected(bad):
    with pytest.raises(CalculatorError):
        add(bad, 1)


@pytest.mark.parametrize(
    ("operation", "a", "b", "expected"),
    [
        ("add", 2, 3, 5),
        ("subtract", 2, 3, -1),
        ("multiply", 2, 3, 6),
        ("divide", 9, 3, 3),
        ("  ADD ", 1, 1, 2),  # case and whitespace are normalised
    ],
)
def test_calculate_dispatch(operation, a, b, expected):
    assert calculate(operation, a, b) == expected


def test_calculate_unknown_operation():
    with pytest.raises(CalculatorError, match="Unknown operation"):
        calculate("power", 2, 3)
