import unittest
from datetime import datetime, timedelta, timezone
from src.signals import classify, detect_signals, update_signal_history

NOW = datetime(2026, 11, 9, 0, 0, tzinfo=timezone.utc)

def article(idx, title, source="Lab A", age=1, kind="paper", summary=""):
    return {
        "id": str(idx), "title": title, "summary": summary, "source": source,
        "kind": kind, "url": "https://example.org/" + str(idx),
        "date": (NOW - timedelta(days=age)).isoformat()
    }

class SignalTests(unittest.TestCase):
    def test_generic_ai_not_signal(self):
        self.assertEqual(classify(article(1, "AI business growth")), [])

    def test_long_term_memory(self):
        self.assertIn("memory-systems", classify(article(1, "New agent memory benchmark")))

    def test_unknown_date_excluded(self):
        x = article(1, "World model benchmark")
        x["date"] = None
        self.assertEqual(detect_signals([x], {}, NOW), [])

    def test_job_excluded(self):
        self.assertEqual(detect_signals([article(1, "MCP developer", kind="job")], {}, NOW), [])

    def test_old_evidence_excluded(self):
        self.assertEqual(detect_signals([article(1, "MCP specification", age=90)], {}, NOW), [])

    def test_initial_baseline_not_rising(self):
        rows = [article(1, "Agent memory benchmark", source="Lab A"),
                article(2, "Agent memory evaluation", source="Lab B")]
        hits = detect_signals(rows, {}, NOW)
        memory = next(x for x in hits if x["theme"] == "memory-systems")
        self.assertEqual(memory["status"], "Baseline (first observation)")
        self.assertEqual(memory["sources_count"], 2)

    def test_history_marks_observed(self):
        rows = [article(1, "Agent memory benchmark")]
        mem = {"items": {}}
        update_signal_history(mem, rows, NOW)
        self.assertTrue(mem["signal_baseline_at"])
        self.assertEqual(mem["signal_history"]["memory-systems"][0]["id"], "1")

    def test_repeat_not_first_seen(self):
        rows = [article(1, "Agent memory benchmark")]
        mem = {"items": {}}
        update_signal_history(mem, rows, NOW)
        signal = next(x for x in detect_signals(rows, mem, NOW)
                      if x["theme"] == "memory-systems")
        self.assertEqual(signal["new_count"], 0)
        self.assertEqual(signal["status"], "Ongoing topic")

    def test_cross_source_possible_attention(self):
        mem = {"signal_baseline_at": NOW.isoformat(), "signal_history": {}}
        rows = [article(1, "MCP tool calling", source="Project A"),
                article(2, "MCP specification", source="Project B")]
        s = next(x for x in detect_signals(rows, mem, NOW)
                 if x["theme"] == "mcp-and-tools")
        self.assertEqual(s["status"], "Possible rising attention")
        self.assertEqual(s["new_count"], 2)

    def test_repeat_id_dedup(self):
        x = article(1, "Agent memory benchmark")
        signals = detect_signals([x, x], {}, NOW)
        s = next(x for x in signals if x["theme"] == "memory-systems")
        self.assertEqual(s["mention_count"], 1)

    def test_history_idempotent(self):
        rows = [article(1, "Agent memory benchmark")]
        mem = {}
        update_signal_history(mem, rows, NOW)
        update_signal_history(mem, rows, NOW)
        self.assertEqual(len(mem["signal_history"]["memory-systems"]), 1)

    def test_multiple_sources_are_not_validation(self):
        sig = next(x for x in detect_signals([
            article(1, "Agent memory benchmark", source="Lab A"),
            article(2, "Agent memory benchmark", source="Lab B")], {}, NOW)
            if x["theme"] == "memory-systems")
        self.assertNotIn("Confirmed", sig["status"])

if __name__ == "__main__":
    unittest.main()
