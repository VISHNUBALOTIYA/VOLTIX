import sqlite3

from voltix.storage import SCHEMA_VERSION, initialize_database, record_audit_event


TABLES = {"schema_version", "app_metadata", "configuration_history", "research_runs", "audit_events"}


def test_database_initialization_creates_schema(tmp_path):
    database = tmp_path / "nested" / "voltix.sqlite3"
    connection = initialize_database(database)
    names = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert TABLES <= names
    assert connection.execute("SELECT MAX(version) FROM schema_version").fetchone()[0] == SCHEMA_VERSION
    connection.close()


def test_database_initialization_is_idempotent(tmp_path):
    database = tmp_path / "voltix.sqlite3"
    first = initialize_database(database)
    record_audit_event(first, "test", "INFO", "safe event", {"token": "not included"})
    first.close()
    second = initialize_database(database)
    assert second.execute("SELECT COUNT(*) FROM schema_version").fetchone()[0] == 1
    assert second.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0] == 1
    timestamp = second.execute("SELECT occurred_at_utc FROM audit_events").fetchone()[0]
    assert timestamp.endswith("+00:00")
    assert isinstance(second, sqlite3.Connection)
    second.close()
