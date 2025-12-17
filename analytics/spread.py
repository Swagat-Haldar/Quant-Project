# analytics/spread.py

import pandas as pd


class SpreadCalculator:
    """
    Computes price spread using hedge ratio.
    """

    def __init__(self, store):
        self.store = store

    def compute(self, symbol_x: str, symbol_y: str, beta: float):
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

        df["spread"] = df["y"] - beta * df["x"]
        return df["spread"]
