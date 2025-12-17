# tests/test_analytics.py
import sys
from pathlib import Path

# Add project root to PYTHONPATH
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

import pandas as pd
import numpy as np
from datetime import datetime, timedelta, timezone

from storage.in_memory_store import InMemoryStore
from analytics.price_stats import PriceStats
from analytics.hedge_ratio import HedgeRatioOLS
from analytics.spread import SpreadCalculator
from analytics.zscore import ZScoreCalculator
from analytics.correlation import RollingCorrelation
from analytics.adf_test import ADFTester


# -------------------------------------------------------
# Helper: create synthetic tick data
# -------------------------------------------------------
def generate_ticks(symbol, start_price=100.0, n=100):
    """
    Generates deterministic synthetic tick data.
    """
    ticks = []
    ts = datetime.now(timezone.utc)

    for i in range(n):
        ticks.append({
            "timestamp": ts + timedelta(seconds=i),
            "symbol": symbol,
            "price": start_price + i * 0.1 + np.random.normal(0, 0.01),
            "qty": 1.0
        })
    return ticks


def setup_store():
    store = InMemoryStore(max_ticks=1000)

    for tick in generate_ticks("btcusdt"):
        store.add_tick(tick)

    for tick in generate_ticks("ethusdt", start_price=50.0):
        store.add_tick(tick)

    return store


# -------------------------------------------------------
# Tests
# -------------------------------------------------------

def test_price_stats():
    store = setup_store()
    stats = PriceStats(store).compute("btcusdt")

    assert stats is not None
    assert "last_price" in stats
    assert stats["last_price"] > 0
    assert stats["volatility"] >= 0


def test_hedge_ratio():
    store = setup_store()
    hedge = HedgeRatioOLS(store).compute("btcusdt", "ethusdt")

    assert hedge is not None
    assert "beta" in hedge
    assert hedge["beta"] > 0
    assert 0 <= hedge["r2"] <= 1


def test_spread_calculation():
    store = setup_store()
    hedge = HedgeRatioOLS(store).compute("btcusdt", "ethusdt")

    spread = SpreadCalculator(store).compute(
        "btcusdt",
        "ethusdt",
        hedge["beta"]
    )

    assert spread is not None
    assert isinstance(spread, pd.Series)
    assert len(spread) > 0


def test_zscore():
    store = setup_store()
    hedge = HedgeRatioOLS(store).compute("btcusdt", "ethusdt")
    spread = SpreadCalculator(store).compute(
        "btcusdt",
        "ethusdt",
        hedge["beta"]
    )

    z = ZScoreCalculator(store).compute(spread, window=20)

    assert z is not None
    assert isinstance(z, pd.Series)
    assert not z.isna().any()


def test_rolling_correlation():
    store = setup_store()
    corr = RollingCorrelation(store).compute(
        "btcusdt",
        "ethusdt",
        window=20
    )

    assert corr is not None
    assert isinstance(corr, pd.Series)
    assert (corr.dropna().abs() <= 1.0001).all()



def test_adf():
    store = setup_store()
    hedge = HedgeRatioOLS(store).compute("btcusdt", "ethusdt")
    spread = SpreadCalculator(store).compute(
        "btcusdt",
        "ethusdt",
        hedge["beta"]
    )

    adf = ADFTester(store).run(spread)

    assert adf is not None
    assert "p_value" in adf
    assert adf["p_value"] >= 0
