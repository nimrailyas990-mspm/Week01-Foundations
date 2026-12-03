"""Calculator tool.

A small, deterministic tool with validated inputs and explicit errors.
In Week 8 this same shape (name -> function, typed arguments, clear failures)
becomes an agent tool for function calling.
"""

from __future__ import annotations

from typing import Callable

Number = int | float


class CalculatorError(ValueError):
    """Raised when a calculation cannot be performed."""


def _validate(*values: object) -> None:
    for value in values:
        # bool is a subclass of int, but True + 1 is almost always a bug.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise CalculatorError(f"Expected a number, got {type(value).__name__}: {value!r}")


def add(a: Number, b: Number) -> Number:
    _validate(a, b)
    return a + b


def subtract(a: Number, b: Number) -> Number:
    _validate(a, b)
    return a - b


def multiply(a: Number, b: Number) -> Number:
    _validate(a, b)
    return a * b


def divide(a: Number, b: Number) -> float:
    _validate(a, b)
    if b == 0:
        raise CalculatorError("Cannot divide by zero")
    return a / b


OPERATIONS: dict[str, Callable[[Number, Number], Number]] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def calculate(operation: str, a: Number, b: Number) -> Number:
    """Run a named operation, e.g. calculate("add", 2, 3) -> 5."""
    func = OPERATIONS.get(operation.strip().lower())
    if func is None:
        raise CalculatorError(
            f"Unknown operation '{operation}'. Choose from: {', '.join(OPERATIONS)}"
        )
    return func(a, b)
