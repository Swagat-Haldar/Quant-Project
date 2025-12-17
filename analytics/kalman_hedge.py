# analytics/kalman_hedge.py

import numpy as np
import pandas as pd


class KalmanHedgeRatio:
    """
    Time-varying hedge ratio using Kalman Filter.
    """

    def compute(self, x: pd.Series, y: pd.Series):
        x, y = x.align(y, join="inner")

        n = len(x)
        beta = np.zeros(n)

        P = 1.0
        Q = 0.0001   # process noise
        R = 0.001    # observation noise

        for t in range(1, n):
            # Prediction
            beta_pred = beta[t - 1]
            P = P + Q

            # Update
            y_hat = beta_pred * x.iloc[t]
            error = y.iloc[t] - y_hat

            K = P * x.iloc[t] / (x.iloc[t] ** 2 * P + R)
            beta[t] = beta_pred + K * error
            P = (1 - K * x.iloc[t]) * P

        return pd.Series(beta, index=x.index)
