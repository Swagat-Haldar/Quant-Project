# analytics/zscore.py

import pandas as pd
from config.settings import AppConfig


class ZScoreCalculator:
    """
    Rolling Z-score of a spread.
    """

    def __init__(self, store):
        self.store = store

    def compute(self, spread: pd.Series, window: int):
        if spread is None or len(spread) < window:
            return None
        
        spread = spread.groupby(spread.index).last()

        if len(spread) < window:
            return None


        rolling_mean = spread.rolling(window).mean()
        rolling_std = spread.rolling(window).std()

        zscore = (spread - rolling_mean) / rolling_std
        return zscore.dropna()
