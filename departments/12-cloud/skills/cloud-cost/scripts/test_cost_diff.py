# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import cost_diff


class CostDiff(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def file(self, name, text):
        path = self.folder / name
        path.write_text(text, encoding="utf-8")
        return str(path)

    def test_numbers(self):
        for text, value in {"1,234.50": 1234.5, "1.234,50": 1234.5, "$5": 5, "(12.00)": -12, "0,5": 0.5, "1,234": 1234, "-3.2": -3.2, "x": None, "": None}.items():
            self.assertEqual(cost_diff.number(text), value, text)

    def test_sums_by_name_and_leaves_totals_out(self):
        path = self.file("a.csv", "ServiceName,EffectiveCost\nS3,1.5\nS3,2.5\nEC2,10\nTotal,14\n")
        self.assertEqual(cost_diff.read(path)[0], {"S3": 4.0, "EC2": 10.0})

    def test_other_separator_and_column(self):
        path = self.file("a.csv", "Region;Cost\nwest;1,5\neast;2,0\n")
        self.assertEqual(cost_diff.read(path, by="Region")[0], {"west": 1.5, "east": 2.0})

    def test_missing_column_is_an_error(self):
        with self.assertRaises(ValueError):
            cost_diff.read(self.file("a.csv", "a,b\n1,2\n"))

    def test_largest_difference_first(self):
        rows = cost_diff.compare({"a": 100, "b": 5}, {"a": 99, "c": 30})
        self.assertEqual([r[0] for r in rows], ["c", "b", "a"])

    def test_limit_and_units(self):
        new, old = self.file("n.csv", "Service,Cost\nEC2,120\n"), self.file("o.csv", "Service,Cost\nEC2,100\n")
        run = lambda *more: subprocess.run([sys.executable, "-B", cost_diff.__file__, new, old, *more], capture_output=True, text=True)
        self.assertEqual(run("--limit", "10").returncode, 1)
        self.assertEqual(run("--limit", "30").returncode, 0)
        self.assertIn("2.0000 now, 2.0000 before", run("--units", "60", "50").stdout)


if __name__ == "__main__":
    unittest.main()
