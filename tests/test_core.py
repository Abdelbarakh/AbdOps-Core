import json
import unittest
from pathlib import Path
from abdops.core import normalize, analyze, digest
from abdops.feeds import parse_atom

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.items = json.loads(Path("web/demo.json").read_text())
    def test_windows(self):
        r = analyze(self.items, "2026-12-29")
        self.assertEqual(len(r["records"]), 7)
        self.assertEqual(r["baseline_count"], 6)
        self.assertEqual(next(t for t in r["trends"] if t["theme"]=="Agents")["recent"], 3)
    def test_dedup(self):
        duplicate = dict(self.items[0], url=self.items[0]["url"]+"#ref")
        self.assertEqual(len(normalize(self.items+[duplicate])), 13)
    def test_invalid(self):
        for bad in [{"url":"javascript:alert(1)"},{"date":"2026-02-30"},{"source":""},{"url":"https://a:b@example.com"}]:
            with self.assertRaises(ValueError):
                normalize([dict(self.items[0], **bad)])
    def test_empty(self):
        self.assertEqual(analyze([], "2026-12-29")["records"], [])
    def test_digest(self):
        self.assertIn("not verified claims", digest(analyze(self.items,"2026-12-29")))
    def test_future(self):
        self.assertFalse(analyze(self.items,"2026-12-01")["records"])
    def test_atom(self):
        raw=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Agent release</title><updated>2026-12-29T00:00:00Z</updated><link href="https://example.com/item"/></entry></feed>'
        self.assertEqual(parse_atom(raw,"Test")[0]["date"],"2026-12-29")
    def test_reject_xml(self):
        with self.assertRaises(ValueError):
            parse_atom(b'<!DOCTYPE foo><foo/>',"Test")
