from pathlib import Path

import pytest

from voltix.config import ConfigurationError, load_config


ROOT = Path(__file__).parents[1]


def test_load_config_has_safe_operating_defaults():
    config = load_config()
    assert config.mode == "research"
    assert config.live_enabled is False
    assert config.display_timezone == "Asia/Kolkata"
    assert config.strategy["strategy"]["name"] == "long_atm_straddle"


def test_live_execution_true_is_rejected(tmp_path):
    settings = tmp_path / "settings.yaml"
    settings.write_text("app:\n  mode: research\nexecution:\n  live_enabled: true\n", encoding="utf-8")
    with pytest.raises(ConfigurationError, match="live_enabled"):
        load_config(settings, ROOT / "config/strategy.yaml")


def test_invalid_mode_is_rejected(tmp_path):
    settings = tmp_path / "settings.yaml"
    settings.write_text("app:\n  mode: live\n", encoding="utf-8")
    with pytest.raises(ConfigurationError, match="app.mode"):
        load_config(settings, ROOT / "config/strategy.yaml")


def test_empty_strategy_is_rejected(tmp_path):
    strategy = tmp_path / "strategy.yaml"
    strategy.write_text("", encoding="utf-8")
    with pytest.raises(ConfigurationError, match="strategy.yaml"):
        load_config(ROOT / "config/settings.yaml", strategy)
