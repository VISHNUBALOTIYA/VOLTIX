# VOLTIX

Local-first research dashboard for intelligent volatility trading.

## Phase 0/1 status

The safe foundation is implemented: validated YAML configuration, rotating
local logs, idempotent SQLite initialization, and a dark Streamlit dashboard.
There is no market feed, broker integration, trading logic, backtest, live
order path, or claimed performance. `execution.live_enabled` is `false`.

## Local setup

Python 3.12.x is required by the project specification. Verify it before
creating the environment:

```bash
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `python3.12` is unavailable, install Python 3.12.x from python.org and do
not remove or modify another Python installation.

## Run

```bash
source .venv/bin/activate
streamlit run dashboard/app.py --server.address 127.0.0.1
```

The app is intentionally data-honest: unavailable integrations show
“Not connected / awaiting data” instead of sample market values.

## Test

```bash
pytest -q
```

Configuration is loaded from `config/settings.yaml` and
`config/strategy.yaml`; `VOLTIX_CONFIG_PATH` can point to an alternate settings
file. SQLite defaults to `data/voltix.sqlite3` and logging defaults to
`logs/voltix.log`. Timestamps are stored in UTC and displayed in
`Asia/Kolkata`.

## Project structure

- `voltix/config.py` — YAML loading and safety validation.
- `voltix/logging_config.py` — rotating structured local logging.
- `voltix/storage.py` — SQLite schema creation and audit persistence.
- `voltix/time_utils.py` — UTC and display-time boundaries.
- `dashboard/app.py` — dashboard-only UI; future services remain separate.
- `tests/` — offline unit tests for configuration, persistence, and timezones.

All unimplemented dashboard pages explicitly report that they are awaiting
authoritative data or implementation. No fake prices, signals, fills, charts,
or performance are generated.
