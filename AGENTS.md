# VOLTIX agent instructions

## Scope

VOLTIX is a local-first research and paper-trading platform for a long ATM
straddle on NIFTY and SENSEX. Work incrementally and preserve the module
boundaries in the master specification.

Until explicitly approved by the user, implement only Phase 0 and Phase 1.
Do not add broker connectivity, external scraping, market-data fabrication,
backtesting, strategy logic, or live order placement.

## Safety requirements

- Keep `app.mode` as `research` or `paper` and keep `execution.live_enabled` false.
- Never place live orders or connect to Zerodha during development.
- Never fabricate prices, signals, fills, performance, or data coverage.
- Fail closed when data, contract identity, risk state, or position state is unknown.
- Keep secrets in local `.env`; never commit or log them.
- Bind Streamlit to `127.0.0.1` by default.
- Store timestamps in UTC and display them in `Asia/Kolkata`.
- Keep the browser UI separate from future background services.

## Development conventions

- Prefer pure, testable functions and small modules.
- Use the repository's configured Python environment; do not uninstall or alter another Python installation.
- Add tests for configuration and persistence changes.
- Run focused tests and import/startup checks after changes.
- Do not begin Phase 2 until the user reviews and approves Phase 0/1.

## Reference

The complete project specification is [docs/VOLTIX_MASTER_SPEC.md](docs/VOLTIX_MASTER_SPEC.md).
The original supplied source document is retained at `docs/VOLTIX_Master_Implementation_Guide.docx`.
