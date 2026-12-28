import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, "skills/scaled-architect/scripts")
from check_gates import review, unique


class Review(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(Path("examples/revocation.json").read_text())

    def test_missing(self):
        self.assertEqual(len(review(self.doc)["blockers"]), 9)

    def test_complete_and_regression(self):
        for row in self.doc["gates"].values():
            row.update(status="verified", evidence="fixture")
        self.assertEqual(review(self.doc)["recommendation"], "HUMAN_REVIEW")
        row["status"] = "failed"
        self.assertEqual(review(self.doc)["recommendation"], "HOLD")

    def test_bad(self):
        with self.assertRaises(ValueError):
            unique([("a", 1), ("a", 2)])
        del self.doc["gates"]["data"]
        with self.assertRaises(ValueError):
            review(self.doc)
