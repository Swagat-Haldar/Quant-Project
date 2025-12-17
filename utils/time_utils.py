# utils/time_utils.py

from datetime import datetime, timezone


def utc_now() -> datetime:
    """
    Returns current UTC time.
    """
    return datetime.now(timezone.utc)


def ensure_utc(dt: datetime) -> datetime:
    """
    Ensures datetime is timezone-aware UTC.
    """
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)
