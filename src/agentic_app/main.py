"""Command-line entry point.

Examples:
    python -m agentic_app.main add 2 3
    python -m agentic_app.main divide 10 4 --json
    python -m agentic_app.main            # interactive mode
"""

from __future__ import annotations

import argparse
import json
import logging
import sys

from agentic_app import __version__
from agentic_app.config import get_settings
from agentic_app.services.processor import process_request


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%H:%M:%S",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentic_app",
        description="Week 1 foundations: a configurable, tested calculator service.",
    )
    parser.add_argument("request", nargs="*", help="e.g. add 2 3")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def run_once(request: str, as_json: bool) -> int:
    result = process_request(request)
    if as_json:
        print(json.dumps(result.to_dict()))
    elif result.ok:
        print(result.result)
    else:
        print(f"Error: {result.error}", file=sys.stderr)
    return 0 if result.ok else 1


def interactive(as_json: bool) -> int:
    print("Enter requests like 'add 2 3'. Type 'quit' to exit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if line.lower() in {"quit", "exit"}:
            return 0
        if line:
            run_once(line, as_json)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    settings = get_settings()
    configure_logging(settings.log_level)
    logging.getLogger(__name__).debug(
        "Starting %s (%s)", settings.app_name, settings.environment
    )

    if args.request:
        return run_once(" ".join(args.request), args.json)

    print(settings.app_name)
    return interactive(args.json)


if __name__ == "__main__":
    raise SystemExit(main())
