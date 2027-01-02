"""Tests for acceptance_check.py. Run: python test_acceptance_check.py"""
import datetime as dt
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import acceptance_check

TODAY = dt.date(2027, 1, 21)
HERE = Path(__file__).parent


def line(**proof):
    return {"id": "S-01", "promise": "A customer who asks for a foreign invoice gets 404", "owner": "Ana", "proof": proof}


class Acceptance(unittest.TestCase):
    def state(self, item):
        return acceptance_check.check_line(item, HERE, TODAY)

    def test_test_must_exist_and_have_been_red(self):
        good = line(kind="test", where=Path(__file__).name + "::test_x", seen_red="2027-01-09")
        self.assertEqual(self.state(good), ("proven", []))
        self.assertIn("does not exist", self.state(line(kind="test", where="tests/none.py", seen_red="2027-01-09"))[1][0])
        self.assertIn("seen this test fail", self.state(line(kind="test", where=Path(__file__).name))[1][0])

    def test_old_trial_is_open(self):
        self.assertEqual(self.state(line(kind="trial", where="restored", date="2027-01-09", valid_days=90))[0], "proven")
        self.assertIn("111 days old", self.state(line(kind="trial", where="restored", date="2026-10-02", valid_days=90))[1][0])

    def test_accepted_needs_a_name_and_an_end(self):
        self.assertEqual(self.state(line(kind="accepted", where="reason", by="Eva", until="2027-01-27"))[0], "accepted")
        self.assertIn("is open now", self.state(line(kind="accepted", where="reason", by="Eva", until="2027-01-20"))[1][0])
        self.assertEqual(len(self.state(line(kind="accepted", where="reason"))[1]), 2)
        self.assertIn("more than a year", self.state(line(kind="accepted", where="r", by="Eva", until="2030-01-01"))[1][0])

    def test_vague_promise(self):
        item = {**line(kind="query", where="x", date="2027-01-20"), "promise": "The portal follows best practices for security"}
        self.assertEqual(self.state(item)[0], "open")

    def run_with(self, text, today="2027-01-21"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "acceptance.json"
            path.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, "-B", acceptance_check.__file__, str(path), "--root", folder, "--today", today], capture_output=True, text=True)

    def test_exit_codes(self):
        good = json.dumps({"lines": [line(kind="query", where="psql -f x.sql", date="2027-01-20")], "not_looked_at": ["app"]})
        result = self.run_with(good)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Not looked at: app", result.stdout)
        self.assertEqual(self.run_with(good, "2027-06-01").returncode, 1)
        self.assertEqual(self.run_with('{"lines": []}').returncode, 2)
        self.assertEqual(self.run_with("no json").returncode, 2)

    def test_the_form_is_valid(self):
        form = json.loads((HERE.parent / "assets" / "acceptance.json").read_text(encoding="utf-8"))
        self.assertTrue(all(acceptance_check.check_line(item, HERE, dt.date(2027, 1, 10))[0] in ("proven", "accepted") or item["proof"]["kind"] == "test" for item in form["lines"]))


if __name__ == "__main__":
    unittest.main()
