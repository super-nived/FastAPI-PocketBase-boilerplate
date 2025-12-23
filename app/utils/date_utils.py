"""Date utility helpers."""

from datetime import datetime, timezone


def now_utc() -> datetime:
    """Return current UTC datetime."""
    return datetime.now(timezone.utc)


def to_iso(dt: datetime) -> str:
    """Convert datetime to ISO string."""
    return dt.astimezone(timezone.utc).isoformat()

