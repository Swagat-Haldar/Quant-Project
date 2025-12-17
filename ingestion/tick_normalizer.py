# ingestion/tick_normalizer.py

from datetime import datetime, timezone


def normalize_trade_message(message: dict) -> dict:
    """
    Normalizes a Binance trade WebSocket message into
    internal tick format.

    Expected Binance trade payload fields:
    - s : symbol
    - p : price
    - q : quantity
    - T : trade time (ms)

    Returns:
    {
        "timestamp": datetime (UTC),
        "symbol": str,
        "price": float,
        "qty": float
    }
    """

    try:
        return {
            "timestamp": datetime.fromtimestamp(
                message["T"] / 1000.0,
                tz=timezone.utc
            ),
            "symbol": message["s"].lower(),
            "price": float(message["p"]),
            "qty": float(message["q"]),
        }
    except (KeyError, TypeError, ValueError):
        # Invalid message structure — ignore safely
        return None
