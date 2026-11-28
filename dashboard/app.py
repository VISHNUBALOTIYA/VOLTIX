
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


def render_page(page: str, config) -> None:
    st.title(f"VOLTIX / {page}")
    st.caption("Intelligent Volatility Trading · local-first research platform")
    if page == "Overview":
        st.markdown("### Research foundation")
        st.write("The dashboard is operational, but no market feed or trading integration is enabled.")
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
    [data-testid="stAppViewContainer"] { background: #0b1220; color: #e5e7eb; }
    [data-testid="stSidebar"] { background: #111827; }
    [data-testid="stMetric"] { background: #172033; border: 1px solid #26334a; padding: 1rem; border-radius: .6rem; }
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
