
"""Streamlit dashboard for the safe VOLTIX Phase 1 foundation."""

from __future__ import annotations

from datetime import datetime, timezone

import streamlit as st

from voltix.config import ConfigurationError, load_config
from voltix.logging_config import configure_logging
from voltix.storage import initialize_database

PAGES = [
    "Overview", "Market Intelligence", "Price Action", "Volatility & Greeks",
    "Institutional Activity", "Global Markets", "Strategy Configuration",
    "Backtesting", "Performance Analytics", "Risk Management", "Execution Monitor",
    "System Health",
]


@st.cache_resource
def foundation():
    config = load_config()
    logger = configure_logging(config.log_path)
    database = initialize_database(config.database_path)
    logger.info("dashboard foundation initialized mode=%s live_enabled=%s", config.mode, config.live_enabled)
    return config, database


def status(message: str = "Not connected — awaiting authoritative data") -> None:
    st.info(message)


def render_architecture() -> None:
    """Render the Phase 1 research architecture without inventing live data."""
    st.markdown(
        """
        <section class="architecture-panel">
          <h2>VOLTIX Intelligence Architecture</h2>
          <div class="architecture-grid">
            <div class="architecture-card blue">
              <h3>Price Action AI</h3>
              <p>Structure, SMC, breakout, retest</p>
            </div>
            <div class="architecture-card green">
              <h3>Volatility AI</h3>
              <p>IV, VIX, Greeks, Gamma</p>
            </div>
            <div class="architecture-card sand">
              <h3>Institutional Flow</h3>
              <p>FII, DII, futures and OI</p>
            </div>
            <div class="architecture-card lavender">
              <h3>Global Intelligence</h3>
              <p>US, Asia, currencies, crude and news</p>
            </div>
          </div>
          <div class="architecture-arrow">↓</div>
          <div class="architecture-wide blue">
            <h3>Multi-Factor Decision Engine</h3>
            <p>Combines market context, volatility, price action and liquidity</p>
          </div>
          <div class="architecture-arrow">↓</div>
          <div class="architecture-wide outline">
            <h3>Five Strategy Engines</h3>
            <p>NIFTY and SENSEX configurations</p>
          </div>
          <div class="architecture-arrow">↓</div>
          <div class="architecture-wide green">
            <h3>Risk Management and Execution</h3>
            <p>Research and paper-ready foundation; live execution disabled</p>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_page(page: str, config) -> None:
    st.title(f"VOLTIX / {page}")
    st.caption("Intelligent Volatility Trading · local-first research platform")
    if page == "Overview":
        st.markdown("### Research foundation")
        st.write("A clear view of the research modules and their safe execution boundary.")
        render_architecture()
        cols = st.columns(3)
        cols[0].metric("Application mode", config.mode.upper())
        cols[1].metric("Live execution", "DISABLED")
        cols[2].metric("Data status", "NOT CONNECTED")
        status("No market values, signals, fills, or performance are available.")
    elif page == "Strategy Configuration":
        st.markdown("### Loaded research configuration")
        st.json(config.strategy)
        status("Research parameters are configuration only; contract and market data are absent.")
    elif page == "System Health":
        st.markdown("### Foundation checks")
        st.success("Configuration loaded")
        st.success("SQLite initialized")
        st.success("Live execution disabled")
        st.caption(f"Last checked (UTC): {datetime.now(timezone.utc).isoformat()}")
    else:
        st.markdown("### Research module status")
        status("Not implemented in Phase 0/1. No fabricated output is displayed.")


def main() -> None:
    st.set_page_config(page_title="VOLTIX", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")
    st.markdown("""<style>
    .architecture-panel { background: #ffffff; border: 1px solid #d9dee8; border-radius: 18px; padding: 1.25rem; margin: 1rem 0 1.5rem; }
    .architecture-panel h2 { color: #111827; font-size: 1.65rem; margin: 0 0 1rem; }
    .architecture-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .75rem; }
    .architecture-card, .architecture-wide { border-radius: 14px; padding: 1.1rem; color: #111827; }
    .architecture-card { min-height: 7rem; }
    .architecture-card h3, .architecture-wide h3 { font-size: 1.15rem; margin: 0 0 .45rem; }
    .architecture-card p, .architecture-wide p { color: #4b5563; font-size: .98rem; line-height: 1.4; margin: 0; }
    .architecture-wide { text-align: center; margin: 0 0 .1rem; }
    .architecture-wide h3 { font-size: 1.3rem; }
    .architecture-arrow { color: #4b5563; font-size: 1.8rem; line-height: 1.4; text-align: center; }
    .blue { background: #eaf0ff; }
    .green { background: #e2f4ef; }
    .sand { background: #fbf0e3; }
    .lavender { background: #f0eafa; }
    .outline { background: #ffffff; border: 1px solid #d9dee8; }
    [data-testid="stMetric"] { background: #ffffff; border: 1px solid #d9dee8; padding: 1rem; border-radius: .75rem; }
    @media (max-width: 640px) { .architecture-grid { grid-template-columns: 1fr; } }
    </style>""", unsafe_allow_html=True)
    st.sidebar.title("⚡ VOLTIX")
    st.sidebar.caption("Research-first · Phase 0/1")
    page = st.sidebar.radio("Navigation", PAGES)
    try:
        config, _ = foundation()
    except ConfigurationError as exc:
        st.error(f"Configuration error: {exc}")
        st.stop()
    render_page(page, config)
    st.sidebar.divider()
    st.sidebar.caption("Local only · 127.0.0.1 · live execution disabled")


if __name__ == "__main__":
    main()
