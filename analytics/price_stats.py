# analytics/price_stats.py

import numpy as np
import pandas as pd
from config.settings import AppConfig


class PriceStats:
    """
    Computes basic price statistics.
    """

    def __init__(self, store):
        self.store = store

    def compute(self, symbol: str):
        df = self.store.get_ticks(symbol)
        if df.empty or len(df) < AppConfig.MIN_POINTS_FOR_ANALYTICS:
            return None

        prices = df["price"]

        returns = prices.pct_change().dropna()

        return {
            "last_price": prices.iloc[-1],
            "mean_price": prices.mean(),
            "volatility": returns.std() * np.sqrt(len(returns)),
            "min_price": prices.min(),
            "max_price": prices.max(),
        }
