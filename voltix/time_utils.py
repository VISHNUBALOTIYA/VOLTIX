"""Timezone helpers used by the dashboard and persistence boundaries."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

DISPLAY_TIMEZONE = ZoneInfo("Asia/Kolkata")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def display_time(value: datetime) -> datetime:
    """Convert an aware UTC timestamp to the configured display timezone."""
    if value.tzinfo is None:
        raise ValueError("timestamps must be timezone-aware")
    return value.astimezone(DISPLAY_TIMEZONE)
