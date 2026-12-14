import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

EVENTS = json.loads((Path(__file__).resolve().parents[1] / "data/mock/atlas.json").read_text())


class AtlasFixture(unittest.TestCase):
    def test_evidence(self):
        self.assertEqual({e["source"] for e in EVENTS}, {"slack", "github", "jira"})
        self.assertEqual(len({e["id"] for e in EVENTS}), len(EVENTS))
        for event in EVENTS:
            self.assertTrue(event["actor"].strip() and event["text"].strip())

    def test_time_window(self):
        times = [datetime.fromisoformat(e["time"]) for e in EVENTS]
        self.assertTrue(all(t.tzinfo == timezone.utc for t in times))
        self.assertEqual(times, sorted(times))
        cutoff = datetime(2023, 3, 1, tzinfo=timezone.utc)
        self.assertEqual([e["id"] for e, t in zip(EVENTS, times) if t < cutoff], ["S1", "J1"])
