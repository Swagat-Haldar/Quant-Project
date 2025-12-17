# """
# Entry point for Quant Analytics Dashboard
# Run using: streamlit run app.py
# """
# import sys
# from pathlib import Path

# # Ensure project root is in PYTHONPATH (required for Streamlit)
# ROOT_DIR = Path(__file__).resolve().parent
# if str(ROOT_DIR) not in sys.path:
#     sys.path.insert(0, str(ROOT_DIR))

# import asyncio
# import threading
# import streamlit as st

# from config.settings import AppConfig
# from config.logging_config import setup_logging

# from ingestion.websocket_client import BinanceWebSocketClient
# from storage.in_memory_store import InMemoryStore
# from storage.sqlite_store import SQLiteStore
# from storage.resampler import Resampler

# from analytics.price_stats import PriceStats
# from analytics.hedge_ratio import HedgeRatioOLS
# from analytics.spread import SpreadCalculator
# from analytics.zscore import ZScoreCalculator
# from analytics.correlation import RollingCorrelation
# from analytics.adf_test import ADFTester

# from alerts.alert_engine import AlertEngine
# from frontend.dashboard import render_dashboard


# # -------------------------------------------------------------------
# # Global shared state (used across threads safely via references)
# # -------------------------------------------------------------------
# store = None
# resampler = None
# alert_engine = None


# # -------------------------------------------------------------------
# # Async WebSocket Runner (runs in background thread)
# # -------------------------------------------------------------------
# def start_websocket_loop(symbols):
#     """
#     Starts Binance WebSocket ingestion in an asyncio event loop.
#     Runs in a background thread so Streamlit UI remains responsive.
#     """
#     async def runner():
#         ws_client = BinanceWebSocketClient(
#             symbols=symbols,
#             store=store
#         )
#         await ws_client.start()

#     loop = asyncio.new_event_loop()
#     asyncio.set_event_loop(loop)
#     loop.run_until_complete(runner())


# # -------------------------------------------------------------------
# # Application Bootstrap
# # -------------------------------------------------------------------
# def bootstrap():
#     """
#     Initializes core application components.
#     This function is idempotent and safe to call once.
#     """
#     global store, resampler, alert_engine

#     # Logging
#     setup_logging()

#     # Storage
#     store = InMemoryStore(max_ticks=AppConfig.MAX_TICKS)
#     sqlite_store = SQLiteStore(AppConfig.SQLITE_DB_PATH)

#     # Resampler
#     resampler = Resampler(
#         store=store,
#         sqlite_store=sqlite_store
#     )

#     # Alert engine
#     alert_engine = AlertEngine()

#     # Start WebSocket ingestion in background thread
#     ws_thread = threading.Thread(
#         target=start_websocket_loop,
#         args=(AppConfig.DEFAULT_SYMBOLS,),
#         daemon=True
#     )
#     ws_thread.start()


# # -------------------------------------------------------------------
# # Streamlit App
# # -------------------------------------------------------------------
# def main():
#     """
#     Streamlit main function.
#     Handles UI rendering and analytics computation orchestration.
#     """

#     st.set_page_config(
#         page_title="Quant Analytics Dashboard",
#         layout="wide"
#     )

#     # Bootstrap once
#     if "bootstrapped" not in st.session_state:
#         bootstrap()
#         st.session_state.bootstrapped = True

#     # -----------------------------
#     # Analytics Engines
#     # -----------------------------
#     price_stats = PriceStats(store)
#     hedge_ratio = HedgeRatioOLS(store)
#     spread_calc = SpreadCalculator(store)
#     zscore_calc = ZScoreCalculator(store)
#     corr_calc = RollingCorrelation(store)
#     adf_tester = ADFTester(store)

#     # -----------------------------
#     # Render Frontend
#     # -----------------------------
#     render_dashboard(
#         store=store,
#         resampler=resampler,
#         price_stats=price_stats,
#         hedge_ratio=hedge_ratio,
#         spread_calc=spread_calc,
#         zscore_calc=zscore_calc,
#         corr_calc=corr_calc,
#         adf_tester=adf_tester,
#         alert_engine=alert_engine
#     )


# # -------------------------------------------------------------------
# # Entry
# # -------------------------------------------------------------------
# if __name__ == "__main__":
#     main()

















"""
Entry point for Quant Analytics Dashboard
Run using: streamlit run app.py
"""
# print(">>> RUNNING APP.PY FROM:", __file__)

# -------------------------------------------------------------------
# Fix Python path for Streamlit
# -------------------------------------------------------------------
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# -------------------------------------------------------------------
# Standard Imports
# -------------------------------------------------------------------
import asyncio
import threading
import streamlit as st

from config.settings import AppConfig
from config.logging_config import setup_logging

from ingestion.websocket_client import BinanceWebSocketClient
from storage.in_memory_store import InMemoryStore
from storage.sqlite_store import SQLiteStore
from storage.resampler import Resampler

from analytics.price_stats import PriceStats
from analytics.hedge_ratio import HedgeRatioOLS
from analytics.spread import SpreadCalculator
from analytics.zscore import ZScoreCalculator
from analytics.correlation import RollingCorrelation
from analytics.adf_test import ADFTester

from alerts.alert_engine import AlertEngine
from frontend.dashboard import render_dashboard

# -------------------------------------------------------------------
# Async WebSocket Runner (Background Thread)
# -------------------------------------------------------------------
def start_websocket_loop(symbols, store):
    """
    Runs Binance WebSocket ingestion in a dedicated asyncio loop.
    """

    async def runner():
        client = BinanceWebSocketClient(
            symbols=symbols,
            store=store
        )
        await client.start()

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(runner())

# -------------------------------------------------------------------
# Bootstrap (RUN ONCE ONLY)
# -------------------------------------------------------------------
def bootstrap():
    """
    Initializes core components exactly once.
    Safe against Streamlit reruns.
    """

    setup_logging()

    # Storage
    store = InMemoryStore(max_ticks=AppConfig.MAX_TICKS)
    sqlite_store = SQLiteStore(AppConfig.SQLITE_DB_PATH)

    # Resampler
    resampler = Resampler(
        store=store,
        sqlite_store=sqlite_store
    )

    # Alert Engine
    alert_engine = AlertEngine()

    # Start WebSocket thread ONCE
    ws_thread = threading.Thread(
        target=start_websocket_loop,
        args=(AppConfig.DEFAULT_SYMBOLS, store),
        daemon=True
    )
    ws_thread.start()

    # Persist in Streamlit session
    st.session_state.store = store
    st.session_state.resampler = resampler
    st.session_state.alert_engine = alert_engine
    st.session_state.websocket_started = True

# -------------------------------------------------------------------
# Streamlit Main
# -------------------------------------------------------------------
def main():
    st.set_page_config(
        page_title="Quant Analytics Dashboard",
        layout="wide"
    )

    # ---------------------------------------------------------------
    # Bootstrap guard (CRITICAL)
    # ---------------------------------------------------------------
    if "websocket_started" not in st.session_state:
        bootstrap()

    store = st.session_state.store
    resampler = st.session_state.resampler
    alert_engine = st.session_state.alert_engine

    # ---------------------------------------------------------------
    # Analytics Engines (Stateless)
    # ---------------------------------------------------------------
    price_stats = PriceStats(store)
    hedge_ratio = HedgeRatioOLS(store)
    spread_calc = SpreadCalculator(store)
    zscore_calc = ZScoreCalculator(store)
    corr_calc = RollingCorrelation(store)
    adf_tester = ADFTester(store)

    # ---------------------------------------------------------------
    # Render Dashboard
    # ---------------------------------------------------------------
    render_dashboard(
        store=store,
        resampler=resampler,
        price_stats=price_stats,
        hedge_ratio=hedge_ratio,
        spread_calc=spread_calc,
        zscore_calc=zscore_calc,
        corr_calc=corr_calc,
        adf_tester=adf_tester,
        alert_engine=alert_engine
    )

# -------------------------------------------------------------------
# Entry
# -------------------------------------------------------------------
if __name__ == "__main__":
    main()
