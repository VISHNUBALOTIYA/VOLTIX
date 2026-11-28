"""Idempotent SQLite initialization for audit-friendly local persistence."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def initialize_database(database_path: str | Path) -> sqlite3.Connection:
    """Create the Phase 0 schema if needed and return a row-factory connection."""
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS schema_version (
            version INTEGER PRIMARY KEY,
            applied_at_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS app_metadata (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            updated_at_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS configuration_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recorded_at_utc TEXT NOT NULL,
            settings_json TEXT NOT NULL,
            strategy_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS research_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            started_at_utc TEXT NOT NULL,
            completed_at_utc TEXT,
            status TEXT NOT NULL,
            notes TEXT
        );
        CREATE TABLE IF NOT EXISTS audit_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            occurred_at_utc TEXT NOT NULL,
            event_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            message TEXT NOT NULL,
            details_json TEXT
        );
        """
    )
    connection.execute(
        "INSERT OR IGNORE INTO schema_version(version, applied_at_utc) VALUES (?, ?)",
        (SCHEMA_VERSION, utc_now()),
    )
    connection.execute(
        "INSERT OR REPLACE INTO app_metadata(key, value, updated_at_utc) VALUES (?, ?, ?)",
        ("schema_version", str(SCHEMA_VERSION), utc_now()),
    )
    connection.commit()
    return connection


def record_audit_event(
    connection: sqlite3.Connection,
    event_type: str,
    severity: str,
    message: str,
    details: dict[str, Any] | None = None,
) -> None:
    """Persist a non-secret audit event with a UTC timestamp."""
    connection.execute(
        """INSERT INTO audit_events
        (occurred_at_utc, event_type, severity, message, details_json)
        VALUES (?, ?, ?, ?, ?)""",
        (utc_now(), event_type, severity, message, json.dumps(details or {}, sort_keys=True)),
    )
    connection.commit()
