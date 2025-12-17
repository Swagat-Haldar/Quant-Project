# analytics/adf_test.py

from statsmodels.tsa.stattools import adfuller
import pandas as pd
from config.settings import AppConfig


class ADFTester:
    """
    Augmented Dickey-Fuller test for stationarity.
    """

    def __init__(self, store):
        self.store = store

    def run(self, spread):

        if spread is None or spread.empty:
            return None
        
        spread = spread.groupby(spread.index).last().dropna()
         
        if len(spread) < AppConfig.MIN_POINTS_FOR_ADF:
            return None

        result = adfuller(spread.dropna(), autolag="AIC")

        return {
            "adf_statistic": result[0],
            "p_value": result[1],
            "used_lags": result[2],
            "n_obs": result[3],
            "critical_values": result[4],
        }
