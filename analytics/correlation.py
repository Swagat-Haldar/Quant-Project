# analytics/correlation.py

import pandas as pd
from config.settings import AppConfig


class RollingCorrelation:
    """
    Rolling correlation between two price series.
    """

    def __init__(self, store):
        self.store = store

    def compute(self, symbol_x: str, symbol_y: str, window: int):
        df_x = self.store.get_ticks(symbol_x)
        df_y = self.store.get_ticks(symbol_y)

        if df_x.empty or df_y.empty:
            return None
        
        df_x = df_x.groupby(df_x.index).last()
        df_y = df_y.groupby(df_y.index).last()


        df = pd.concat(
            [df_x["price"], df_y["price"]],
            axis=1,
            join="inner"
        )
        df.columns = ["x", "y"]

        if len(df) < window:
            return None

        return df["x"].rolling(window).corr(df["y"])
    