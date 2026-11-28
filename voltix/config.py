"""Validated configuration loading for the VOLTIX foundation."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Raised when configuration is missing or unsafe."""


@dataclass(frozen=True)
class VoltixConfig:
    """Configuration values used by the Phase 0/1 application."""

    mode: str
    display_timezone: str
    live_enabled: bool
    database_path: Path
    log_path: Path
    strategy: dict[str, Any]


def _read_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise ConfigurationError(f"Configuration file does not exist: {path}")
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Invalid YAML in {path}: {exc}") from exc
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise ConfigurationError(f"Configuration root must be a mapping: {path}")
    return value


def load_config(
    settings_path: str | Path | None = None,
    strategy_path: str | Path | None = None,
    env_path: str | Path | None = None,
) -> VoltixConfig:
    """Load and validate settings and strategy YAML files.

    Only non-market operational defaults are supplied here. Market data and
    contract identity are intentionally never inferred or fabricated.
    """
    project_root = Path(__file__).resolve().parents[1]
    settings = Path(settings_path or os.getenv("VOLTIX_CONFIG_PATH", project_root / "config/settings.yaml"))
    strategy = Path(strategy_path or project_root / "config/strategy.yaml")
    if env_path:
        load_dotenv(env_path, override=False)
    else:
        load_dotenv(project_root / ".env", override=False)

    raw = _read_yaml(settings)
    strategy_raw = _read_yaml(strategy)
    app = raw.get("app", {})
    execution = raw.get("execution", {})
    storage = raw.get("storage", {})
    if not isinstance(app, dict) or not isinstance(execution, dict) or not isinstance(storage, dict):
        raise ConfigurationError("app, execution, and storage must be mappings")

    mode = app.get("mode", "research")
    if mode not in {"research", "paper"}:
        raise ConfigurationError("app.mode must be either 'research' or 'paper'")
    live_enabled = execution.get("live_enabled", False)
    if live_enabled is not False:
        raise ConfigurationError("execution.live_enabled must remain false in Phase 0/1")
    display_timezone = app.get("display_timezone", "Asia/Kolkata")
    if display_timezone != "Asia/Kolkata":
        raise ConfigurationError("app.display_timezone must be Asia/Kolkata")

    database_path = Path(storage.get("database_path", "data/voltix.sqlite3"))
    log_path = Path(storage.get("log_path", "logs/voltix.log"))
    if not database_path.is_absolute():
        database_path = project_root / database_path
    if not log_path.is_absolute():
        log_path = project_root / log_path
    if not strategy_raw:
        raise ConfigurationError("strategy.yaml must contain explicit research parameters")
    return VoltixConfig(mode, display_timezone, live_enabled, database_path, log_path, strategy_raw)
