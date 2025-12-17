# export/exporter.py

import pandas as pd
from io import StringIO


def dataframe_to_csv(df: pd.DataFrame) -> str:
    """
    Converts a pandas DataFrame to CSV string.
    Useful for Streamlit download buttons.

    Returns empty string if df is None or empty.
    """
    if df is None or df.empty:
        return ""

    buffer = StringIO()
    df.to_csv(buffer)
    return buffer.getvalue()


def series_to_csv(series: pd.Series, name: str = "value") -> str:
    """
    Converts a pandas Series to CSV string.
    """
    if series is None or series.empty:
        return ""

    df = series.to_frame(name=name)
    buffer = StringIO()
    df.to_csv(buffer)
    return buffer.getvalue()
