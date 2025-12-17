import pandas as pd

def resample_price_volume(df: pd.DataFrame, timeframe: str):
    """
    Resample tick data into price + volume.

    Price  -> last price in interval
    Volume -> sum of quantity in interval
    """
    if df.empty:
        return None

    # Ensure unique timestamps
    df = df.groupby(df.index).last()

    price = df["price"].resample(timeframe).last()
    volume = df["qty"].resample(timeframe).sum()

    out = pd.DataFrame({
        "price": price,
        "volume": volume
    }).dropna()

    return out


