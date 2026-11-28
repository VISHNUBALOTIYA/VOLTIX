VOLTIX — Master Specification

Project: VOLTIX — Intelligent Volatility Trading
Version: 1.0
Architecture: Local-first, research-first
Initial platform: macOS
Dashboard: Streamlit
Database: SQLite
Primary instruments: NIFTY and SENSEX
Initial strategy: Long ATM Straddle

1. Project Objective

VOLTIX is a modular options research, analytics, backtesting and future execution platform.

The initial objective is to research a long ATM straddle strategy on NIFTY and SENSEX using reliable historical data, transparent calculations, risk controls and reproducible backtests.

The platform must prioritize:

Data integrity

Accurate timestamps

Explainable signals

Reproducible research

Risk management

Auditability

Modular architecture

Separation of analytics and execution

The application must initially run locally on a MacBook.

2. Initial Development Scope

Only Phase 0 and Phase 1 are authorized initially.

Phase 0 — Project foundation

Repository structure and project hygiene.

Python environment guidance.

Dependency management.

Configuration management.

Logging framework.

SQLite database initialization.

Documentation.

Basic automated tests.

Phase 1 — Dashboard foundation

Build a professional Streamlit dashboard with navigation for:

Overview

Market Intelligence

Price Action

Volatility and Greeks

Institutional Activity

Global Markets

Strategy Configuration

Backtesting

Performance Analytics

Risk Management

Execution Monitor

System Health

For modules not yet implemented, display an explicit status such as:

Not connected — awaiting implementation or data

Do not display fabricated market values, signals or performance.

Phase 2 and beyond

Require explicit user approval before implementing:

Market data collection

Price action analytics

Historical options analysis

Strategy engine

Backtesting

Paper trading

Broker connectivity

Live trading

3. Non-Negotiable Safety Rules

Default operating mode must be research or paper.

execution.live_enabled must remain false.

Never connect to Zerodha or place orders during the initial build.

Never fabricate market data, historical results, fills, signals or profitability.

Store credentials in a Git-ignored .env file.

Never print API tokens or secrets in application logs.

Bind Streamlit to 127.0.0.1.

Store timestamps in UTC.

Display market timestamps in Asia/Kolkata.

Fail closed when market data, contract identity, position state or risk state is uncertain.

The dashboard must never own the future trading or risk-management loop.

No live execution without explicit user authorization.

4. Technology Stack

Component

Technology

Language

Python 3.12.x

IDE

Visual Studio Code

Dashboard

Streamlit

Data processing

Pandas, NumPy

Numerical calculations

SciPy

Visualization

Plotly

Database

SQLite

Time-series storage

Parquet

Configuration

YAML

Environment variables

python-dotenv

Testing

pytest

Database access

SQLAlchemy

Future broker integration

Zerodha Kite Connect

Python 3.15 must not be uninstalled or modified. Install Python 3.12 alongside it.

5. Proposed Project Structure

VOLTIX/
├── AGENTS.md
├── README.md
├── requirements.txt
├── pyproject.toml
├── .env.example
├── .gitignore
├── main.py
│
├── config/
│   ├── settings.yaml
│   ├── instruments.yaml
│   └── strategy.yaml
│
├── data/
│   ├── historical/
│   ├── live/
│   ├── processed/
│   ├── results/
│   └── instruments/
│
├── collector/
├── analytics/
├── price_action/
├── institutional/
├── global_intelligence/
│
├── strategy/
│   └── models/
│
├── backtest/
├── execution/
├── risk/
├── storage/
│
├── dashboard/
│   └── pages/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── logs/
└── docs/
    ├── VOLTIX_MASTER_SPEC.md
    └── CODEX_START_PROMPT.md

6. Strategy Definition — Long ATM Straddle

The initial strategy buys:

One ATM Call Option (CE).

One ATM Put Option (PE).

Both options must have:

The same underlying.

The same strike.

The same expiry.

Premiums may be different. Never select different strikes simply to make premiums equal.

Initial research defaults

Parameter

Initial value

Illustrative capital

₹100,000

Maximum quantity

One lot per leg

Premium deployment ceiling

₹25,000

Entry window

09:20–11:30 IST

Normal review

25 minutes

Maximum holding

60 minutes

Overnight holding

Not allowed

Combined loss trigger

₹3,500

These are research settings, not guaranteed risk limits or recommendations.

Combined position P&L

Calculate:

Combined P&L = CE P&L + PE P&L - charges

Both legs must be managed as one combined position.

The combined loss trigger overrides any individual leg's profit or trend signal.

Research parameters

Test the following stop-loss variants:

10%

15%

20%

Test target variants:

15%

20%

30%

Also evaluate trailing-profit logic and different premium-difference tolerances.

7. Five Strategy Configurations

The research dashboard must compare these five configurations:

NIFTY Friday — early-cycle volatility expansion.

NIFTY Monday — pre-expiry.

NIFTY Tuesday — expiry-day.

SENSEX Wednesday — pre-expiry.

SENSEX Thursday — expiry-day.

Important: Never hardcode expiry weekdays as permanent contract facts. Resolve actual expiries, holidays, lot sizes and contract specifications from authoritative contract data.

8. Price Action Intelligence

Price Action Intelligence is the highest-priority future analytics module.

It should include:

Candlestick analysis

Bullish and bearish engulfing.

Hammer and inverted hammer.

Shooting star.

Doji.

Inside bars.

Outside bars.

Momentum candles.

Candle body and wick ratios.

Market structure

Higher highs and higher lows.

Lower highs and lower lows.

Confirmed swing highs and lows.

Break of Structure (BOS).

Change of Character (CHoCH).

Range detection.

Support and resistance

Previous-day high.

Previous-day low.

Previous-day close.

Opening range high and low.

Session high and low.

Confirmed swing levels.

Breakout analysis

Breakout and breakdown.

Retest.

Failed breakout.

Liquidity sweep.

Volume confirmation.

Relative volume.

Price-volume divergence.

Market regime

Classify market conditions as:

Trending.

Ranging.

Compressed.

Expanding.

Unstable.

Multi-timeframe analysis

Timeframe

Purpose

15-minute

Market context

5-minute

Confirmation

3-minute

Primary signal and holding analysis

1-minute

Execution research

Signals must use completed candles only. No repainting or look-ahead bias.

Research scoring model

Feature

Weight

Market structure

20

Breakout

20

Support/resistance

15

Candle strength

15

Volume

15

Momentum

10

Multi-timeframe agreement

5

Experimental score bands:

80–100: Strong.

65–79: Good.

45–64: Mixed.

Below 45: Weak.

These scores are research features, not probabilities.

9. EMA and VWAP Analytics

3-minute 9 EMA

Use completed 3-minute candles of the configured underlying reference.

Close above EMA(9): bullish state.

Close below EMA(9): bearish state.

An opposite-side completed close ends the corresponding trend-extension state.

EMA must be an analytical input, not an override of combined risk controls.

Option 5-minute VWAP

Calculate separate session VWAP for:

CE.

PE.

Use option prices and volume.

Historical VWAP must be disabled when reliable historical option volume is unavailable.

The precise VWAP exit interpretation remains configurable pending user confirmation.

10. Volatility and Greeks

The future volatility module must include:

India VIX.

NIFTY implied volatility.

SENSEX implied volatility.

CE and PE implied volatility separately.

Delta.

Gamma.

Vega.

Theta.

Use appropriate pricing assumptions and document them.

Compare Black-Scholes spot-based calculations with Black-76 futures-based calculations where appropriate.

Use reliable bid/ask or mid prices where available. Reject stale, crossed, zero or illiquid quotes.

Historical volatility comparisons must use same-time-of-day historical distributions where possible.

India VIX is broad 30-day NIFTY volatility context, not a short-term direction signal.

11. Institutional Intelligence

Future research features:

FII/FPI cash activity.

DII cash activity.

FII index futures activity.

Participant-wise open interest and volume where officially available.

Three-day, five-day and ten-day trends.

Store:

Report date.

Source.

Publication timestamp.

Availability timestamp.

Provisional/final status.

Never use information before its actual publication time in historical simulations.

SMC-style features may include:

BOS.

CHoCH.

Order-block candidate zones.

Fair value gaps.

Equal highs and lows.

Liquidity sweeps.

Displacement.

Premium/discount zones.

These are price-based interpretations. Never claim to observe private institutional orders.

12. Global Market Intelligence

Future module should capture:

S&P 500.

Nasdaq 100.

Dow Jones.

US VIX.

GIFT NIFTY.

Nikkei.

Hang Seng.

Shanghai Composite.

USD/INR.

Brent crude.

US 10-year yield.

Gold.

Include previous US session and pre-market/Asian market context.

Track relevant events:

Federal Reserve announcements.

RBI announcements.

Inflation releases.

Employment data.

Geopolitical events.

Indian economic announcements.

Every observation must include source and timestamp. Global context must never independently trigger a trade.

13. Performance Analytics

Compare all five configurations using:

Net P&L.

Win rate.

Average win.

Average loss.

Maximum drawdown.

25-minute versus extended exits.

Successful volatility expansions.

Gamma breakout performance.

Best trading time.

Best IV/VIX conditions.

Underperforming configurations.

Performance must be calculated from verified trades and realistic costs.

14. Data Architecture

Data pipeline:

Authorised source → immutable raw archive → normalization → quality checks → analytics → strategy → backtest → paper execution → future live adapter.

Use:

SQLite for metadata, configurations, runs and audit records.

Parquet for historical time-series and derived datasets.

Versioned derived datasets.

Immutable raw data.

Every record should preserve relevant fields:

Timestamp.

Underlying.

Contract/token ID.

Expiry.

Strike.

CE/PE.

OHLC.

LTP.

Volume.

Open interest.

Bid/ask, if available.

Underlying price.

Calculated IV and Greeks.

Data source.

Ingestion timestamp.

Quality flags.

Store timestamps in UTC and display in IST.

Do not assume Zerodha provides complete historical expired-option minute data or historical option-chain snapshots. Validate historical coverage before claiming backtest validity.

15. Execution Architecture — Future Only

The future execution layer must separate:

Signal generation.

Risk validation.

Order creation.

Broker communication.

Position reconciliation.

Audit logging.

Paper execution must be the default.

Future live execution must handle:

Partial fills.

Rejections.

Duplicate orders.

Non-atomic two-leg fills.

Network failure.

Broker reconciliation.

Emergency shutdown.

Persistent position state.

The broker must remain the source of truth for actual positions.

The Streamlit dashboard must not run the future execution loop.

16. Open Decisions

Before later phases, confirm:

Python 3.12 patch version and Mac architecture.

Authorised historical options-data provider.

Exact option VWAP exit interpretation.

Daily loss lockout.

Market-close safety buffer.

Current broker API and exchange requirements.

17. Final Development Rule

Build incrementally.

After Phase 0 and Phase 1:

Run automated tests.

Verify database initialization.

Verify dashboard startup.

Verify configuration validation.

Verify no secrets are committed.

Report completed files and test results.

Stop and request user approval before Phase 2.

No live trading is enabled in this repository state.