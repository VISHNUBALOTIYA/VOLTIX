from datetime import datetime, timezone

import pytest

from voltix.time_utils import display_time


def test_display_time_converts_utc_to_kolkata():
    value = display_time(datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc))
    assert value.isoformat() == "2026-01-01T17:30:00+05:30"


def test_display_time_rejects_naive_timestamp():
    with pytest.raises(ValueError, match="timezone-aware"):
        display_time(datetime(2026, 1, 1, 12, 0))
