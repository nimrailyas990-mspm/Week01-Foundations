"""Application configuration.

Settings are read from environment variables. For local development, values can
also be placed in a `.env` file at the project root (copy `.env.example`).
Real environment variables always take priority over `.env` values.

Never commit `.env` — it is listed in `.gitignore`.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
VALID_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


def load_env_file(path: Path) -> None:
    """Load KEY=VALUE pairs from a .env file into os.environ.

    Existing environment variables are not overwritten. Blank lines and lines
    starting with '#' are ignored. Surrounding quotes on values are removed.
    """
    if not path.is_file():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


@dataclass(frozen=True)
class Settings:
    """Typed, read-only application settings."""

    app_name: str = "Agentic AI Systems Engineering"
    environment: str = "development"
    log_level: str = "INFO"

    @classmethod
    def from_env(cls, env_file: Path | None = None) -> "Settings":
        load_env_file(env_file or PROJECT_ROOT / ".env")

        log_level = os.getenv("LOG_LEVEL", cls.log_level).upper()
        if log_level not in VALID_LOG_LEVELS:
            raise ValueError(
                f"Invalid LOG_LEVEL '{log_level}'. Use one of: {sorted(VALID_LOG_LEVELS)}"
            )

        return cls(
            app_name=os.getenv("APP_NAME", cls.app_name),
            environment=os.getenv("ENVIRONMENT", cls.environment),
            log_level=log_level,
        )


def get_settings() -> Settings:
    """Return settings for the current environment."""
    return Settings.from_env()
