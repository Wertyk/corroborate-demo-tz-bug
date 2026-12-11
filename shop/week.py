from datetime import datetime, timezone


def order_week(ts: float) -> int:
    """Return the order's ISO week in the shop's local calendar."""
    return datetime.fromtimestamp(ts, tz=timezone.utc).isocalendar().week
