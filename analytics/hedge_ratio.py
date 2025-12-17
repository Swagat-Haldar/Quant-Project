# analytics/hedge_ratio.py

import pandas as pd
import statsmodels.api as sm
from config.settings import AppConfig


class HedgeRatioOLS:
    """
    Computes hedge ratio using OLS regression.
    """

    def __init__(self, store):
        self.store = store

    def compute(self, symbol_x: str, symbol_y: str):
        df_x = self.store.get_ticks(symbol_x)
        df_y = self.store.get_ticks(symbol_y)

        if df_x.empty or df_y.empty:
             return None

    # 🔴 FIX: ensure unique timestamps
        df_x = df_x.groupby(df_x.index).last()
        df_y = df_y.groupby(df_y.index).last()
        
        df = pd.concat(
            [df_x["price"], df_y["price"]],
            axis=1,
            join="inner"
        )
        df.columns = ["x", "y"]

        if len(df) < AppConfig.MIN_POINTS_FOR_ANALYTICS:
            return None

        X = sm.add_constant(df["x"])
        model = sm.OLS(df["y"], X).fit()

        return {
            "alpha": model.params["const"],
            "beta": model.params["x"],
            "r2": model.rsquared,
        }
