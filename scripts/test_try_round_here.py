"""python3 -m unittest scripts/test_try_round_here.py (run in CI with the repo-safety job)."""

import sys
import unittest
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from try_round_here import report, rows  # noqa: E402

RESULT = {"seconds": 200, "summary": {"forecast": "error: HTTP Error 429", "outlook": "built 18 points",
                                      "rivers": "built 115 rivers", "dams": "built 35 dams"},
          "sources": [{"source_id": "tmd_cap", "status": "ok", "message": None, "items_seen": 3},
                      {"source_id": "tmd_radar", "status": "failed", "message": "a | b", "items_seen": 0}]}
PROBES = [{"name": "GISTDA", "ok": True, "said": "HTTP 401", "seconds": 1.0}]


class Report(unittest.TestCase):
    def test_a_part_counts_only_when_it_says_what_it_built(self):
        reached = {name: ok for name, ok, _ in rows(RESULT, PROBES)}
        self.assertEqual(reached, {"tmd_cap": True, "tmd_radar": False, "forecast": False, "outlook": True,
                                   "rivers": True, "dams": True, "flows": False, "GISTDA": True})

    def test_the_report_counts_and_keeps_the_table_whole(self):
        text = report(RESULT, PROBES, datetime(2026, 12, 25, tzinfo=UTC))
        self.assertIn("5 of 8 reached", text)
        self.assertIn("| tmd_radar | **NO** | a / b |", text)

    def test_a_round_that_stopped_says_why(self):
        lines = rows({"summary": {"error": "OSError: disk"}, "sources": []}, [])
        self.assertIn(("round", False, "OSError: disk"), lines)


if __name__ == "__main__":
    unittest.main()
