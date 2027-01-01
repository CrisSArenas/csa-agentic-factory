# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

import forecast

START = date(2026, 1, 1)


class Forecast(unittest.TestCase):
    def run_with(self, values, *more, header="day,gb\n"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.csv"
            path.write_text(header + "".join(f"{START + timedelta(days=i)},{v}\n" for i, v in enumerate(values)), encoding="utf-8")
            return subprocess.run([sys.executable, "-B", forecast.__file__, str(path), *more], capture_output=True, text=True)

    def test_straight_line(self):
        result = self.run_with([100 + 2 * i for i in range(60)], "--limit", "300")
        self.assertEqual(result.returncode, 0)
        self.assertIn("about 2026-04-11", result.stdout)
        self.assertIn("+60 in 30 days (straight line)", result.stdout)

    def test_growth_in_percent(self):
        result = self.run_with([100 * 1.01 ** i for i in range(90)], "--limit", "1000")
        self.assertIn("steady growth", result.stdout)
        self.assertIn("about 2026-08-21", result.stdout)

    def test_decide_now(self):
        self.assertEqual(self.run_with([100 + 2 * i for i in range(60)], "--limit", "230").returncode, 1)
        self.assertEqual(self.run_with([100 + 2 * i for i in range(60)], "--limit", "100").returncode, 1)

    def test_no_trend(self):
        self.assertEqual(self.run_with([50, 52, 49, 51, 50, 48, 51, 50, 52, 49], "--limit", "100").returncode, 3)
        self.assertEqual(self.run_with([100 - i for i in range(20)], "--limit", "200").returncode, 3)

    def test_bad_input(self):
        self.assertEqual(self.run_with([1, 2, 3], "--limit", "9").returncode, 2)
        self.assertEqual(self.run_with([1, "x", 3], "--limit", "9").returncode, 2)


if __name__ == "__main__":
    unittest.main()
