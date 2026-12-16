import json
import unittest
from pathlib import Path

from pydantic import ValidationError

from backend.contracts import Evidence, Investigation

ROWS = json.loads((Path(__file__).parents[1] / "data/mock/atlas.json").read_text())
T = ROWS[0]["time"]
REF = {"source": "slack", "id": "S1"}


def event(row):
    return {"evidence": row, "ingested_at": "2026-12-16T12:00:00Z"}


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "events": [event(row) for row in reversed(ROWS)],
            "entities": [
                {"id": key, "kind": kind, "name": name, "first_seen": T, "last_seen": T}
                for key, kind, name in [
                    ("p1", "person", "Dev A"),
                    ("t1", "technology", "GCP"),
                ]
            ],
            "relationships": [
                {
                    "subject": "p1",
                    "predicate": "ADVOCATED_FOR",
                    "object": "t1",
                    "occurred_at": T,
                    "citation": REF,
                    "status": "observed",
                }
            ],
            "segments": [
                {
                    "text": "Dev A proposed GCP.",
                    "status": "observed",
                    "citations": [REF],
                }
            ],
        }

    def test_round_trip_and_order(self):
        result = Investigation(**self.data)
        self.assertEqual(
            result, Investigation.model_validate_json(result.model_dump_json())
        )
        self.assertEqual([row.id for row in result.timeline()], ["S1", "J1", "G1"])

    def test_offsets_and_ties(self):
        row = dict(ROWS[0], source="github", time="2023-01-10T14:30:00+05:30")
        result = Investigation(events=[event(ROWS[0]), event(row)])
        self.assertEqual(result.timeline()[0].source, "github")
        self.assertEqual(
            result.timeline()[0].time.isoformat(), "2023-01-10T09:00:00+00:00"
        )

    def test_invalid_evidence(self):
        for patch in [
            {"time": T[:-1]},
            {"time": 123},
            {"time": None},
            {"actor": " "},
            {"source": "unknown"},
            {"extra": True},
        ]:
            with self.subTest(patch=patch), self.assertRaises(ValidationError):
                Evidence(**(ROWS[0] | patch))

    def test_reject_duplicates(self):
        for field in ("events", "entities"):
            with self.subTest(field=field), self.assertRaises(ValidationError):
                Investigation(**(self.data | {field: self.data[field] * 2}))

    def test_invalid_references(self):
        for field, patch in [
            ("segments", {"citations": []}),
            ("segments", {"citations": [dict(REF, source="jira")]}),
            ("segments", {"status": "certain"}),
            ("relationships", {"subject": "missing"}),
            ("relationships", {"occurred_at": ROWS[1]["time"]}),
            ("relationships", {"citation": dict(REF, id="missing")}),
            ("entities", {"first_seen": ROWS[1]["time"]}),
            ("entities", {"first_seen": ROWS[1]["time"], "last_seen": ROWS[2]["time"]}),
        ]:
            records = list(self.data[field])
            records[0] = records[0] | patch
            with self.subTest(patch=patch), self.assertRaises(ValidationError):
                Investigation(**(self.data | {field: records}))

    def test_no_evidence(self):
        self.assertEqual(Investigation(events=[]).segments, ())
