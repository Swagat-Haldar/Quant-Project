# config/settings.py

from pathlib import Path


class AppConfig:
    """
    Central configuration for the application.
    All tunable parameters should live here.
    """

    # -------------------------------------------------
    # Project Paths
    # -------------------------------------------------
    BASE_DIR = Path(__file__).resolve().parent.parent

    DATA_DIR = BASE_DIR / "data"
    RAW_DATA_DIR = DATA_DIR / "raw"
    PROCESSED_DATA_DIR = DATA_DIR / "processed"

    SQLITE_DB_PATH = BASE_DIR / "data" / "ticks.db"

    # -------------------------------------------------
    # WebSocket / Market Data
    # -------------------------------------------------
    BINANCE_WS_BASE_URL = "wss://fstream.binance.com/ws"

    DEFAULT_SYMBOLS = [
        "btcusdt",
        "ethusdt"
    ]

    # -------------------------------------------------
    # Storage
    # -------------------------------------------------
    # Maximum ticks to keep in memory per symbol
    MAX_TICKS = 200_000

    # -------------------------------------------------
    # Resampling Intervals
    # -------------------------------------------------
    SUPPORTED_TIMEFRAMES = {
        "1s": "1S",
        "1m": "1T",
        "5m": "5T"
    }

    DEFAULT_TIMEFRAME = "1m"

    # -------------------------------------------------
    # Analytics Parameters
    # -------------------------------------------------
    DEFAULT_ROLLING_WINDOW = 60
    MAX_ROLLING_WINDOW = 500

    ZSCORE_ALERT_THRESHOLD = 2.0

    # Minimum data points required before enabling analytics
    MIN_POINTS_FOR_ANALYTICS = 30
    MIN_POINTS_FOR_ADF = 50

    # -------------------------------------------------
    # UI / Refresh Settings
    # -------------------------------------------------
    UI_REFRESH_INTERVAL_MS = 500

    # -------------------------------------------------
    # Logging
    # -------------------------------------------------
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
