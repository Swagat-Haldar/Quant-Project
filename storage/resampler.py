# storage/resampler.py

import pandas as pd
from config.settings import AppConfig


class Resampler:
    """
    Resamples tick data into fixed intervals.
    """

    def __init__(self, store, sqlite_store=None):
        """
        :param store: InMemoryStore
        :param sqlite_store: SQLiteStore (optional)
        """
        self.store = store
        self.sqlite_store = sqlite_store

    def resample(self, symbol: str, timeframe: str) -> pd.DataFrame:
        """
        Resamples ticks for a symbol into OHLCV bars.

        :param symbol: trading symbol
        :param timeframe: one of SUPPORTED_TIMEFRAMES
        """
        if timeframe not in AppConfig.SUPPORTED_TIMEFRAMES:
            raise ValueError("Unsupported timeframe")

        df = self.store.get_ticks(symbol)
        if df.empty:
            return df

        rule = AppConfig.SUPPORTED_TIMEFRAMES[timeframe]

        bars = df.resample(rule).agg(
            price=("price", "last"),
            volume=("qty", "sum")
        ).dropna()

        return bars
