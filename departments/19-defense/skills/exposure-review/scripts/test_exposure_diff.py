"""Tests for exposure_diff.py. Run: python test_exposure_diff.py"""
import datetime as dt
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import exposure_diff

TODAY = dt.date(2027, 1, 15)
GOOD = {"address": "shop.example.com", "owner": "shop", "reason": "orders", "next_look": "2027-07-01"}


class ExposureDiff(unittest.TestCase):
    def kinds(self, agreed, found):
        return [(r[0], r[1]) for r in exposure_diff.compare(agreed, found, TODAY)]

    def test_same_is_quiet(self):
        self.assertEqual(self.kinds({"shop.example.com": GOOD}, {"shop.example.com": {}}), [])

    def test_new_comes_first(self):
        result = self.kinds({"old.example.com": {**GOOD, "owner": "unknown"}}, {"new.example.com": {}})
        self.assertEqual(result, [("NEW", "new.example.com"), ("INCOMPLETE", "old.example.com"), ("GONE", "old.example.com")])

    def test_late_and_missing_dates(self):
        self.assertEqual(self.kinds({"a": {**GOOD, "next_look": "2026-12-31"}}, {"a": {}}), [("LATE", "a")])
        self.assertEqual(self.kinds({"a": {**GOOD, "next_look": ""}}, {"a": {}}), [("INCOMPLETE", "a")])

    def run_with(self, agreed, found):
        with tempfile.TemporaryDirectory() as folder:
            one, two = Path(folder) / "a.csv", Path(folder) / "f.csv"
            one.write_text(agreed, encoding="utf-8")
            two.write_text(found, encoding="utf-8")
            return subprocess.run([sys.executable, "-B", exposure_diff.__file__, str(one), str(two), "--today", "2027-01-15"], capture_output=True, text=True)

    def test_whole_way(self):
        table = "address,owner,reason,next_look\nShop.example.com.,shop,orders,2027-07-01\n"
        self.assertEqual(self.run_with(table, "address\nhttps://shop.example.com/login\n").returncode, 0)
        result = self.run_with(table, "address\nshop.example.com\ntest.example.com\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("NEW        test.example.com", result.stdout)

    def test_empty_or_wrong_file_is_no_success(self):
        self.assertEqual(self.run_with("address\na\n", "address\n").returncode, 2)
        self.assertEqual(self.run_with("name\na\n", "address\na\n").returncode, 2)


if __name__ == "__main__":
    unittest.main()
