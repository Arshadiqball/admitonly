import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import memorycourt

class MemoryCourtTests(unittest.TestCase):
    def test_two_runs_same_evidence_admits(self):
        court = {}
        self.assertEqual(memorycourt.cite(court, "port", "run-1", "notes.md:3"), "candidate")
        self.assertEqual(memorycourt.cite(court, "port", "run-2", "notes.md:3"), "admitted")

    def test_different_evidence_stays_candidate(self):
        court = {}
        memorycourt.cite(court, "port", "run-1", "notes.md:3")
        self.assertEqual(memorycourt.cite(court, "port", "run-2", "other.md:1"), "candidate")

    def test_same_run_cannot_cite_twice(self):
        court = {}
        memorycourt.cite(court, "port", "run-1", "notes.md:3")
        with self.assertRaises(ValueError):
            memorycourt.cite(court, "port", "run-1", "notes.md:3")

    def test_blank_evidence_rejected(self):
        with self.assertRaises(ValueError):
            memorycourt.cite({}, "port", "run-1", " ")

if __name__ == "__main__":
    unittest.main()
