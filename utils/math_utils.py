# utils/math_utils.py

import numpy as np


def safe_divide(a, b):
    """
    Safely divide two numbers.
    Returns 0 if denominator is zero.
    """
    try:
        return a / b if b != 0 else 0.0
    except Exception:
        return 0.0


def rolling_zscore(series, window):
    """
    Computes rolling z-score.
    """
    mean = series.rolling(window).mean()
    std = series.rolling(window).std()
    return (series - mean) / std
