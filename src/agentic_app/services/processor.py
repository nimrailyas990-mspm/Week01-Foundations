"""Request processor.

Turns a plain-text request such as "add 2 3" into a tool call and returns a
structured result. It never raises for bad user input — it returns a result
with ok=False and an error message, which is how later agent loops will
report tool failures back to the LLM as observations.
"""

from __future__ import annotations

import logging
from dataclasses import asdict, dataclass

from agentic_app.tools.calculator import CalculatorError, calculate

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class ProcessResult:
    ok: bool
    request: str
    result: float | int | None = None
    error: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


def _parse_number(text: str) -> int | float:
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError as exc:
            raise CalculatorError(f"'{text}' is not a number") from exc


def process_request(request: str) -> ProcessResult:
    """Process a request in the form '<operation> <a> <b>'."""
    logger.debug("Received request: %r", request)
    parts = request.split()

    if len(parts) != 3:
        error = "Request must look like: <operation> <a> <b>  (e.g. 'add 2 3')"
        logger.warning("Invalid request format: %r", request)
        return ProcessResult(ok=False, request=request, error=error)

    operation, raw_a, raw_b = parts
    try:
        a, b = _parse_number(raw_a), _parse_number(raw_b)
        value = calculate(operation, a, b)
    except CalculatorError as exc:
        logger.warning("Calculation failed for %r: %s", request, exc)
        return ProcessResult(ok=False, request=request, error=str(exc))

    logger.info("Processed %r -> %s", request, value)
    return ProcessResult(ok=True, request=request, result=value)
