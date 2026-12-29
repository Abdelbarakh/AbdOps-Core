"""Time-windowed, conservative trend assessment of observed items.

We measure *first-seen items in a bounded set of configured feeds*.
This is not a measure of worldwide adoption, impact, independent confirmation,
or performance improvement.
"""
from datetime import datetime, timedelta, timezone

from src.verification import publisher_family


def parse_date(text):
    if not text:
        return None
    try:
        d = datetime.fromisoformat(str(text).replace("Z", "+00:00"))
        return d.astimezone(timezone.utc) if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except (ValueError, TypeError, OverflowError):
        return None


def _family(record):
    return publisher_family(record) if record.get("url") else record.get("source", "unknown")


def evaluate_trend(theme, memory, now, window_days=7):
    """Two equal prior/current windows using first-seen timestamps only.

    The first window always requires the first baseline be at least two full
    windows old. The current partial day does not establish a growth rate.
    """
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    now = now.astimezone(timezone.utc)
    first = parse_date(memory.get("signal_baseline_at"))
    empty = {
        "status": "Insufficient history",
        "window_days": window_days,
        "recent_first_seen": 0,
        "previous_first_seen": 0,
        "recent_publishers": 0,
        "explanation": "Need two complete, comparable observation windows.",
    }
    if not first or (now - first) < timedelta(days=window_days * 2):
        return empty
    current_start = now - timedelta(days=window_days)
    previous_start = current_start - timedelta(days=window_days)
    recent, previous = {}, {}
    for entry in memory.get("signal_history", {}).get(theme, []):
        observed = parse_date(entry.get("observed_at"))
        if not observed or observed > now or observed < previous_start or not entry.get("id"):
            continue
        if observed >= current_start:
            recent[entry["id"]] = entry
        else:
            previous[entry["id"]] = entry
    current_count, previous_count = len(recent), len(previous)
    families = {_family(x) for x in recent.values()}
    result = {
        "status": "Observed activity (no growth conclusion)",
        "window_days": window_days,
        "recent_first_seen": current_count,
        "previous_first_seen": previous_count,
        "recent_publishers": len(families),
        "explanation": "Counts cover this configured source sample only.",
    }
    if current_count >= 3 and len(families) >= 2 and current_count >= (previous_count * 1.5) and current_count > previous_count:
        result["status"] = "Possible rise in observed attention"
        result["explanation"] = (
            "More first-seen items in the last complete comparison window; "
            "check publication patterns, syndication and sample coverage."
        )
    elif current_count == 0 and previous_count:
        result["status"] = "No new observed items"
    return result
