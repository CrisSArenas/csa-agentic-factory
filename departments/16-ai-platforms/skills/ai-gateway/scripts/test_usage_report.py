# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import usage_report

PRICES = {"m1": {"in": 4, "cached": 0.2, "write": 5, "out": 20}}


class UsageReport(unittest.TestCase):
    def test_both_ways_of_counting(self):
        self.assertEqual(usage_report.tokens({"input_tokens": 400, "cache_read_input_tokens": 2100, "cache_creation_input_tokens": 0, "output_tokens": 100}), (400, 2100, 0, 100))
        self.assertEqual(usage_report.tokens({"input_tokens": 2500, "input_tokens_details": {"cached_tokens": 2100}, "output_tokens": 100}), (400, 2100, 0, 100))
        self.assertEqual(usage_report.tokens({"prompt_tokens": 2500, "prompt_tokens_details": None, "completion_tokens": 100}), (2500, 0, 0, 100))

    def test_price(self):
        self.assertAlmostEqual(usage_report.price((400, 2100, 0, 100), PRICES["m1"]), (1600 + 420 + 2000) / 1e6)

    def test_groups_and_unknown_models(self):
        calls = [{"model": "m1", "team": "a", "usage": {"input_tokens": 1000000, "output_tokens": 0}}, {"model": "x", "team": "a", "usage": {"input_tokens": 5}}, {"model": "m1"}]
        groups, unknown, empty = usage_report.report(calls, PRICES, "team")
        self.assertEqual(groups["a"][0], 2)
        self.assertAlmostEqual(groups["a"][5], 4)
        self.assertEqual((unknown, empty), ({"x": 1}, 1))

    def run_with(self, log, *more):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "l").write_text(log, encoding="utf-8")
            (Path(folder) / "p").write_text(json.dumps(PRICES), encoding="utf-8")
            return subprocess.run([sys.executable, "-B", usage_report.__file__, str(Path(folder) / "l"), "--prices", str(Path(folder) / "p"), *more], capture_output=True, text=True)

    def test_bill_is_compared(self):
        line = json.dumps({"model": "m1", "team": "a", "usage": {"input_tokens": 1000000}})
        self.assertEqual(self.run_with(line, "--total-bill", "4.05").returncode, 0)
        self.assertEqual(self.run_with(line, "--total-bill", "8").returncode, 1)

    def test_broken_line(self):
        result = self.run_with("{}\nnope\n")
        self.assertEqual(result.returncode, 2)
        self.assertIn("line 2", result.stderr)


if __name__ == "__main__":
    unittest.main()
