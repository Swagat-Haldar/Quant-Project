# analytics/backtest.py

import pandas as pd
import numpy as np


class MeanReversionBacktest:
    """
    Simple mean-reversion backtest on spread using Z-score.
    """

    def run(
        self,
        spread: pd.Series,
        zscore: pd.Series,
        entry_threshold: float = 2.0,
        exit_threshold: float = 0.0,
    ):
        if spread is None or zscore is None:
            return None

        spread = spread.align(zscore, join="inner")[0]
        zscore = zscore.align(spread, join="inner")[0]

        position = 0
        pnl = []
        positions = []

        for i in range(1, len(spread)):
            z = zscore.iloc[i]

            # Entry
            if position == 0:
                if z > entry_threshold:
                    position = -1
                elif z < -entry_threshold:
                    position = 1

            # Exit
            elif abs(z) < exit_threshold:
                position = 0

            pnl.append(position * (spread.iloc[i] - spread.iloc[i - 1]))
            positions.append(position)

        pnl_series = pd.Series(pnl, index=spread.index[1:])
        returns = pnl_series.fillna(0)

        sharpe = (
            returns.mean() / returns.std() * np.sqrt(252)
            if returns.std() != 0
            else 0
        )

        return {
            "pnl": pnl_series.cumsum(),
            "total_pnl": pnl_series.sum(),
            "win_rate": (returns > 0).mean(),
            "sharpe": sharpe,
        }
