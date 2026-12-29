import json
import tempfile
import unittest
from datetime import datetime,timezone,timedelta
from pathlib import Path
from unittest.mock import patch
from src.agent import item,run,choose
from src.state import LocalState,PrivateGitHubState
from src.integrations import parse_mcp,parse_notes

NOW=datetime(2026,1,1,12,tzinfo=timezone.utc)
CONF=json.loads(Path("config.example.json").read_text())
def fixture():
    return item("Agent runtime with MCP tool calling","https://example.com/a","Benchmark comparison","Fixture","release",NOW-timedelta(hours=2))
class BotTests(unittest.TestCase):
    def test_dry_run_no_delivery_no_state(self):
        with tempfile.TemporaryDirectory() as d:
            store=LocalState(Path(d)/"state.json")
            with patch("src.agent.telegram_send") as send:
                result=run([fixture()],store,CONF,NOW)
                send.assert_not_called()
            self.assertTrue(any("Original source" in m for m in result))
            self.assertFalse(store.path.exists())
    def test_successful_send_deduplicates(self):
        with tempfile.TemporaryDirectory() as d:
            store=LocalState(Path(d)/"state.json")
            with patch("src.agent.telegram_send") as send:
                run([fixture()],store,CONF,NOW,send=True)
                self.assertEqual(send.call_count,2)
                send.reset_mock()
                run([fixture()],store,CONF,NOW,send=True)
                send.assert_not_called()
    def test_failed_send_no_sent_marker(self):
        with tempfile.TemporaryDirectory() as d:
            store=LocalState(Path(d)/"state.json")
            with patch("src.agent.telegram_send",side_effect=RuntimeError("fail")):
                with self.assertRaises(RuntimeError):run([fixture()],store,CONF,NOW,send=True)
            self.assertFalse(store.path.exists())
    def test_public_state_rejected(self):
        with patch.object(PrivateGitHubState,"request",return_value={"private":False}):
            with self.assertRaises(ValueError): PrivateGitHubState("owner/repo","dummy")
    def test_mcp_metadata(self):
        data={"papers":[{"id":"2601.12345v2","title":"Agent memory","published":"2026-01-01","abstract":"A benchmark"},{"id":"not-a-paper","url":"https://bad.example/x"}]}
        self.assertEqual(parse_mcp(data)[0]["url"],"https://arxiv.org/abs/2601.12345")
        self.assertEqual(len(parse_mcp(data)),1)
    def test_notes_only_known_ids(self):
        raw=json.dumps({"items":[{"id":"unknown","why":"x","action":"y"},{"id":"a","why":"valid","action":"experiment"}]})
        self.assertEqual(list(parse_notes(raw,{"a"})),["a"])

    def test_default_digest_is_english_without_model(self):
        with tempfile.TemporaryDirectory() as d:
            store=LocalState(Path(d)/"state.json")
            with patch("src.agent.codex_notes") as model:
                messages=run([fixture()],store,CONF,NOW)
                model.assert_not_called()
            self.assertTrue(messages)
            self.assertFalse(any("\u0600"<=ch<="\u06ff" for ch in "".join(messages)))
            self.assertIn("state machine"," ".join(messages))
