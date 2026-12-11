from datetime import datetime


def order_week(ts: float) -> int:
    """Return the order's ISO week using the shop's local time zone."""
    return datetime.fromtimestamp(ts).astimezone().isocalendar().week
