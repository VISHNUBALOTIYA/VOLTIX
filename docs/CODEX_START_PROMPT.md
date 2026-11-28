VOLTIX — Codex Implementation Instructions

You are the senior Python architect and developer for VOLTIX — Intelligent Volatility Trading.

Your task is to build a clean, modular, reliable local-first research platform.

1. Read Documentation First

Before writing or modifying any code, read these files completely:

AGENTS.md

docs/VOLTIX_MASTER_SPEC.md

Treat them as the authoritative project requirements.

Do not ignore any safety or architecture requirement.

2. Inspect Existing Environment

Inspect:

Current project directory.

Existing source files.

Python installation.

Python version.

Virtual environment.

Installed packages.

Git repository status.

Do not delete, overwrite or replace existing user files without first explaining the impact and requesting approval.

Python 3.15 may already be installed. Do not uninstall or modify it.

Use Python 3.12.x for VOLTIX once available.

If Python 3.12 is unavailable, report the requirement and provide installation instructions. Do not silently use an unsupported interpreter.

3. Initial Implementation Scope

Implement Phase 0 and Phase 1 only.

A. Project hygiene

Create or verify:

README.md

requirements.txt

pyproject.toml

.gitignore

.env.example

AGENTS.md

Project directory structure.

Ensure .env, virtual environments, logs, local databases and generated datasets are excluded from Git where appropriate.

B. Configuration management

Implement YAML configuration loading.

Requirements:

Load settings from config/settings.yaml.

Load strategy parameters from config/strategy.yaml.

Validate required fields.

Provide safe defaults.

Reject invalid configurations with clear errors.

Do not silently substitute missing market or trading values.

Ensure execution.live_enabled defaults to false.

Support only research or paper mode initially.

C. Structured logging

Implement local structured logging.

Requirements:

Timestamped logs.

Log levels.

Module names.

Clear error messages.

Rotating log files.

No API secrets or tokens in logs.

D. SQLite initialization

Create a database initialization module.

Include schema versioning and tables for:

Application metadata.

Configuration history.

Research runs.

Audit events.

Use SQLAlchemy or a clearly documented SQLite implementation.

Database initialization must be safe to execute more than once.

Store timestamps in UTC.

E. Streamlit dashboard

Create a polished, professional local dashboard.

Use a dark, modern financial-analytics design.

Suggested navigation:

Overview.

Market Intelligence.

Price Action.

Volatility & Greeks.

Institutional Activity.

Global Markets.

Strategy Configuration.

Backtesting.

Performance Analytics.

Risk Management.

Execution Monitor.

System Health.

For unimplemented features, show clear status indicators:

Not connected.

Awaiting data.

Not implemented.

Research only.

Do not generate fake charts, fake prices, fake trades or fabricated performance.

Display a clear message when no real data is available.

Bind Streamlit only to:

127.0.0.1

F. Tests

Implement automated tests for:

Configuration loading.

Invalid configuration handling.

Safe defaults.

Live execution disabled by default.

Database initialization.

Repeat database initialization.

Schema version creation.

Use pytest.

Tests must not require internet access or broker credentials.

4. Dependencies

Use compatible versions of:

streamlit

pandas

numpy

scipy

pyarrow

plotly

PyYAML

python-dotenv

SQLAlchemy

pytest

Do not install unnecessary packages.

Keep dependencies documented in requirements.txt and use compatible version constraints.

Do not add kiteconnect or establish a broker connection during this phase.

5. Safety Restrictions

These restrictions are mandatory:

Do not connect to Zerodha.

Do not call Kite Connect APIs.

Do not place orders.

Do not enable live execution.

Do not scrape market websites.

Do not download or invent market data.

Do not claim any backtest results.

Do not fabricate signals.

Do not request API keys or passwords.

Do not expose secrets in logs or the UI.

The following setting must remain false:

execution.live_enabled: false

The application must operate in research or paper mode only.

6. Architecture Rules

Maintain separation between:

Dashboard.

Configuration.

Storage.

Logging.

Analytics.

Strategy.

Risk.

Execution.

The dashboard must not own future trading or risk-management loops.

Use timezone-aware timestamps.

Store timestamps in UTC and display market times in Asia/Kolkata.

Keep modules small, reusable and testable.

Avoid monolithic Python files.

7. Documentation

Update README.md with:

Project overview.

Requirements.

Python environment setup.

Virtual environment activation.

Dependency installation.

Dashboard startup.

Test execution.

Project structure.

Current implementation status.

Document all configuration fields.

Add comments where calculations or architectural decisions need clarification.

8. Verification

After implementation:

Run all unit tests.

Verify SQLite initialization.

Verify repeated initialization.

Verify YAML validation.

Verify Streamlit startup.

Verify local binding is 127.0.0.1.

Verify no broker connection is attempted.

Verify live execution is disabled.

Verify .env is Git-ignored.

Report any remaining limitations.

Do not claim a test passed unless it was actually executed.

9. Final Report

When Phase 0 and Phase 1 are complete, provide:

Files created.

Files modified.

Architecture summary.

Dependencies installed.

Tests executed.

Test results.

Dashboard startup command.

Any unresolved issues.

Do not start Phase 2 automatically.

Stop and ask the user for approval before implementing Phase 2.

10. First Action

Start by inspecting the existing repository and environment.

Then propose the implementation plan.

After reviewing the plan, implement Phase 0 and Phase 1 only.

Do not make any live trading or broker changes.

The priority is a reliable, safe and testable foundation — not quick trading automation.