"""Bounded high-priority Telegram alerts between daily newsletters.

A published title being highly relevant does NOT establish a breakthrough.
No model claims, off-platform scraping, or untrusted code execution here.
"""
from datetime import datetime, timezone
from html import escape
from zoneinfo import ZoneInfo

from src.signals import THEMES, classify
from src.verification import evidence_summary, publisher_family


def _time(value):
    if not value:
        return None
    try:
        d = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return d.astimezone(timezone.utc) if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError, OverflowError):
        return None


def local_day(now, zone="Europe/Berlin"):
    return now.astimezone(ZoneInfo(zone)).date().isoformat()


def _fresh(item, now, max_hours):
    published = _time(item.get("date"))
    if not published:
        return False
    age = (now - published).total_seconds() / 3600
    return -1 <= age <= max_hours


def select_alerts(items, memory, config, now, score_fn):
    """Select at most one or two credible, fresh, never-sent *updates*.

    Strong matches must be in the TITLE, not only in promotional descriptions.
    For paper items, require at least one other publisher family mentioning the
    same technical theme in this fetched sample, or explicit evaluation cues.
    """
    conf = config.get("alerts", {})
    if not conf.get("enabled", False):
        return []
    zone = config.get("profile", {}).get("timezone", "Europe/Berlin")
    day = local_day(now, zone)
    history = memory.get("alert_history", [])
    today = [r for r in history if r.get("day") == day]
    remaining = max(0, conf.get("max_per_day", 2) - sum(len(r.get("ids", [])) for r in today))
    if not remaining:
        return []
    last = max((_time(r.get("sent_at")) for r in history if _time(r.get("sent_at"))),
               default=None)
    if last and (now - last).total_seconds() < conf.get("min_hours_between", 4) * 3600:
        return []

    max_hours = conf.get("max_published_age_hours", 36)
    theme_families = {}
    for x in items:
        if x.get("kind") == "job" or not _fresh(x, now, max_hours * 2):
            continue
        for t in classify(x):
            theme_families.setdefault(t, set()).add(publisher_family(x))
    seen = set()
    choices = []
    for x in items:
        uid = x.get("id")
        if not uid or uid in seen or x.get("kind") not in ("paper", "release", "news"):
            continue
        seen.add(uid)
        if memory.get("items", {}).get(uid, {}).get("sent_at") or not _fresh(x, now, max_hours):
            continue
        title_themes = classify(dict(x, summary=""))
        if not title_themes:
            continue
        score, _ = score_fn(x, config, now)
        if score < conf.get("min_score", 28):
            continue
        if x["kind"] == "paper":
            # Multi-source topical attention is not independent verification.
            has_other_publisher = any(
                len(theme_families.get(t, set())) >= 2 for t in title_themes)
            cue = evidence_summary(x).lower()
            has_eval_cue = ("benchmark" in cue or "baseline" in cue or
                            "reproducib" in cue)
            if not has_other_publisher and not has_eval_cue:
                continue
        choices.append(dict(x, alert_score=score, alert_themes=title_themes))
    choices.sort(key=lambda x: (x["alert_score"], x.get("date") or ""), reverse=True)
    return choices[:min(remaining, conf.get("max_per_run", 1))]


def format_alerts(selected, now):
    messages = []
    for item in selected:
        theme = item["alert_themes"][0]
        info = THEMES.get(theme, {})
        title = escape(item["title"])
        published = (item.get("date") or "")[:10]
        messages.append(
            "🚨 <b>ABDOPS — TECH UPDATE</b>\n"
            "High-priority NEW item from monitored sources; NOT a verified breakthrough.\n\n"
            f"<b>{title}</b>\n"
            f"📚 {escape(item.get('source',''))} · {escape(item.get('kind',''))} · {published}\n"
            f"🎯 {escape(info.get('label','Emerging AI'))}\n"
            f"💡 {escape(info.get('why','Inspect what changed and how the method works.'))}\n"
            f"🔍 {escape(evidence_summary(item))}\n"
            f"🧪 {escape(info.get('experiment','Design a small experiment and compare against a baseline.'))}\n"
            f'<a href="{escape(item["url"], quote=True)}">Original source</a>\n'
            "⚠️ Worth monitoring does not mean scientifically validated."
        )
    return messages
