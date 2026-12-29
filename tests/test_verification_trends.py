import unittest
from datetime import datetime, timedelta, timezone

from src.verification import publisher_family, evidence_audit, evidence_summary
from src.trends import evaluate_trend

NOW = datetime(2026, 11, 9, tzinfo=timezone.utc)


def record(idx, days_ago, source, url=None):
    return {
        "id": str(idx), "source": source,
        "url": url or ("https://github.com/org" + str(idx) + "/repo/releases/tag/v1"),
        "observed_at": (NOW - timedelta(days=days_ago)).isoformat(),
    }


class EvidenceTests(unittest.TestCase):
    def test_arxiv_publisher_family(self):
        self.assertEqual(publisher_family({"url": "https://arxiv.org/abs/2601.12345"}), "arxiv")

    def test_git_repos_distinct(self):
        a = publisher_family({"url": "https://github.com/org1/repo/releases/tag/v1"})
        b = publisher_family({"url": "https://github.com/org2/repo/releases/tag/v1"})
        self.assertNotEqual(a, b)

    def test_github_blog_not_same_as_repo(self):
        a = publisher_family({"url": "https://github.blog/changelog/foo"})
        b = publisher_family({"url": "https://github.com/a/b/releases/tag/v1"})
        self.assertNotEqual(a, b)

    def test_claim_never_verified_by_keyword(self):
        item = {"id": "a", "title": "Benchmark improves versus baseline", "summary": "Code released",
                "url": "https://arxiv.org/abs/2601.12345", "date": NOW.isoformat(),
                "kind": "paper"}
        audit = evidence_audit(item)
        self.assertIn("benchmark", audit["textual_cues"])
        self.assertIn("baseline_comparison", audit["textual_cues"])
        self.assertFalse(audit["claim_verified"])
        self.assertIn("NOT", evidence_summary(item))

    def test_no_benchmark_is_not_evidence(self):
        item = {"id": "a", "title": "New agent demo", "url": "https://github.com/a/b",
                "date": NOW.isoformat(), "kind": "news", "summary": "Exciting"}
        self.assertEqual(evidence_audit(item)["textual_cues"], [])

    def test_missing_date_flagged(self):
        item = {"id": "a", "title": "World models", "url": "https://arxiv.org/abs/3",
                "kind": "paper", "date": None}
        self.assertFalse(evidence_audit(item)["source_date_present"])


class TrendTests(unittest.TestCase):
    def test_no_baseline_no_growth(self):
        self.assertEqual(evaluate_trend("mcp-and-tools", {}, NOW)["status"],
                         "Insufficient history")

    def test_insufficient_two_windows(self):
        memory = {
            "signal_baseline_at": (NOW - timedelta(days=8)).isoformat(),
            "signal_history": {"mcp-and-tools": [record(1, 1, "a")]},
        }
        self.assertEqual(evaluate_trend("mcp-and-tools", memory, NOW)["status"],
                         "Insufficient history")

    def test_cross_publisher_growth(self):
        history = [record(i, 2, "a") for i in range(3)]
        history += [record(10, 3, "b", "https://github.com/other/repo/releases/tag/v2")]
        history += [record(20, 10, "z")]
        memory = {
            "signal_baseline_at": (NOW - timedelta(days=20)).isoformat(),
            "signal_history": {"mcp-and-tools": history},
        }
        t = evaluate_trend("mcp-and-tools", memory, NOW)
        self.assertEqual(t["status"], "Possible rise in observed attention")
        self.assertEqual(t["recent_first_seen"], 4)
        self.assertEqual(t["previous_first_seen"], 1)

    def test_same_publisher_no_growth_label(self):
        history = [record(i, 2, "same", "https://github.com/one/repo/releases/tag/v" + str(i))
                   for i in range(4)]
        memory = {
            "signal_baseline_at": (NOW - timedelta(days=20)).isoformat(),
            "signal_history": {"mcp-and-tools": history},
        }
        self.assertNotEqual(evaluate_trend("mcp-and-tools", memory, NOW)["status"],
                            "Possible rise in observed attention")

    def test_future_ignored(self):
        memory = {
            "signal_baseline_at": (NOW - timedelta(days=20)).isoformat(),
            "signal_history": {"mcp-and-tools": [record(1, -2, "future")]},
        }
        self.assertEqual(evaluate_trend("mcp-and-tools", memory, NOW)["recent_first_seen"], 0)

    def test_deduplicate_first_seen_ids(self):
        memory = {
            "signal_baseline_at": (NOW - timedelta(days=20)).isoformat(),
            "signal_history": {"mcp-and-tools": [record(1, 1, "a"), record(1, 1, "a")]},
        }
        self.assertEqual(evaluate_trend("mcp-and-tools", memory, NOW)["recent_first_seen"], 1)


if __name__ == "__main__":
    unittest.main()
