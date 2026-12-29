import unittest
from datetime import datetime, timedelta, timezone

from src.alerts import select_alerts, format_alerts
from src.agent import item, score

NOW = datetime(2026, 11, 9, 12, 0, tzinfo=timezone.utc)
CONF = {
    "profile": {"timezone": "Europe/Berlin", "topics": {
        "agent runtime": 15, "agent security": 15, "mcp": 14, "world model": 15}},
    "digest": {"no_jobs": True},
    "alerts": {
        "enabled": True, "min_score": 25, "max_published_age_hours": 36,
        "max_per_run": 1, "max_per_day": 2, "min_hours_between": 4,
    },
}


def make(idx, title, kind="release", hours=2, source="Project X"):
    return item(title, "https://github.com/project" + str(idx) + "/repo/releases/tag/v1",
                "Version details", source, kind,
                NOW - timedelta(hours=hours))


class AlertTests(unittest.TestCase):
    def test_fresh_high_priority_alert(self):
        rows = [make(1, "Agent Runtime overhaul MCP tool calling")]
        found = select_alerts(rows, {"items": {}}, CONF, NOW, score)
        self.assertEqual(len(found), 1)
        self.assertIn("Agent Runtime", format_alerts(found, NOW)[0])

    def test_no_job_alert(self):
        rows = [make(1, "Agent Runtime MCP internship", kind="job")]
        self.assertEqual(select_alerts(rows, {"items": {}}, CONF, NOW, score), [])

    def test_old_item_skipped(self):
        rows = [make(1, "Agent Runtime MCP", hours=100)]
        self.assertEqual(select_alerts(rows, {"items": {}}, CONF, NOW, score), [])

    def test_repeated_url_skipped(self):
        x = make(1, "Agent Runtime MCP")
        memory = {"items": {x["id"]: {"sent_at": NOW.isoformat()}}}
        self.assertEqual(select_alerts([x], memory, CONF, NOW, score), [])

    def test_topic_only_in_summary_not_alert(self):
        x = make(1, "A generic release")
        x["summary"] = "agent runtime, agent security, mcp"
        self.assertEqual(select_alerts([x], {"items": {}}, CONF, NOW, score), [])

    def test_no_date_skipped(self):
        x = make(1, "Agent Runtime MCP")
        x["date"] = None
        self.assertEqual(select_alerts([x], {"items": {}}, CONF, NOW, score), [])

    def test_daily_cap(self):
        x = make(1, "Agent Runtime MCP")
        m = {"items": {}, "alert_history": [
            {"day": "2026-11-09", "sent_at": (NOW - timedelta(hours=10)).isoformat(), "ids": ["a", "b"]}]}
        self.assertEqual(select_alerts([x], m, CONF, NOW, score), [])

    def test_min_interval(self):
        x = make(1, "Agent Runtime MCP")
        m = {"items": {}, "alert_history": [
            {"day": "2026-11-09", "sent_at": (NOW - timedelta(hours=1)).isoformat(), "ids": ["a"]}]}
        self.assertEqual(select_alerts([x], m, CONF, NOW, score), [])

    def test_max_one_per_run(self):
        rows = [make(1, "Agent Runtime MCP"),
                make(2, "Agent Security Prompt Injection")]
        self.assertEqual(len(select_alerts(rows, {"items": {}}, CONF, NOW, score)), 1)

    def test_no_unsafe_markup(self):
        x = make(1, "Agent Runtime MCP <script>alert(1)</script>")
        hits = select_alerts([x], {"items": {}}, CONF, NOW, score)
        self.assertEqual(len(hits), 1)
        self.assertNotIn("<script>", format_alerts(hits, NOW)[0])

    def test_paper_without_evaluation_excluded(self):
        rows = [make(1, "Agent Runtime MCP", kind="paper")]
        self.assertEqual(select_alerts(rows, {"items": {}}, CONF, NOW, score), [])

    def test_paper_with_eval_cue_allowed(self):
        x = make(1, "Agent Runtime MCP benchmark", kind="paper")
        self.assertEqual(len(select_alerts([x], {"items": {}}, CONF, NOW, score)), 1)


if __name__ == "__main__":
    unittest.main()
