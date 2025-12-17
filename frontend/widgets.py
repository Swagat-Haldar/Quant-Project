# frontend/widgets.py

import streamlit as st
from config.settings import AppConfig


def sidebar_controls(available_symbols):
    """
    Renders sidebar controls and returns user selections.
    """

    st.sidebar.header("Controls")

    symbols = st.sidebar.multiselect(
        "Select Symbols",
        options=available_symbols,
        default=available_symbols[:2] if len(available_symbols) >= 2 else available_symbols
    )

    timeframe = st.sidebar.selectbox(
        "Timeframe",
        options=list(AppConfig.SUPPORTED_TIMEFRAMES.keys()),
        index=list(AppConfig.SUPPORTED_TIMEFRAMES.keys()).index(AppConfig.DEFAULT_TIMEFRAME)
    )

    rolling_window = st.sidebar.slider(
        "Rolling Window",
        min_value=10,
        max_value=AppConfig.MAX_ROLLING_WINDOW,
        value=AppConfig.DEFAULT_ROLLING_WINDOW
    )

    z_threshold = st.sidebar.number_input(
        "Z-Score Alert Threshold",
        value=AppConfig.ZSCORE_ALERT_THRESHOLD,
        step=0.1
    )

    run_adf = st.sidebar.button("Run ADF Test")

    return {
        "symbols": symbols,
        "timeframe": timeframe,
        "rolling_window": rolling_window,
        "z_threshold": z_threshold,
        "run_adf": run_adf,
    }
