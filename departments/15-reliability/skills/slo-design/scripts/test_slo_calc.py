# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import subprocess
import sys
import unittest

import slo_calc


def run(*arguments):
    return subprocess.run([sys.executable, "-B", slo_calc.__file__, *arguments], capture_output=True, text=True)


class SloCalc(unittest.TestCase):
    def test_known_speeds_for_30_days(self):
        self.assertAlmostEqual(slo_calc.burn_rate(0.02, 1, 30), 14.4)
        self.assertAlmostEqual(slo_calc.burn_rate(0.05, 6, 30), 6)
        self.assertAlmostEqual(slo_calc.burn_rate(0.10, 72, 30), 1)

    def test_budget_in_minutes_and_events(self):
        out = run("--slo", "99.9", "--events", "400000").stdout
        self.assertIn("0.1% = 43 min 12 s", out)
        self.assertIn("400 events", out)

    def test_duration(self):
        self.assertEqual(slo_calc.duration(25920), "7 h 12 min")
        self.assertEqual(slo_calc.duration(0.2), "0 s")

    def test_chain(self):
        self.assertAlmostEqual(slo_calc.chain([99.9, 99.9, 99.9]), 99.7003, 3)

    def test_impossible_alarm_is_named(self):
        self.assertIn("never possible", run("--slo", "90").stdout)

    def test_empty_budget(self):
        self.assertEqual(run("--slo", "99.9", "--events", "400000", "--bad", "720").returncode, 1)

    def test_forecast(self):
        calm = run("--slo", "99.9", "--events", "100000", "--bad", "50", "--day", "10")
        self.assertEqual(calm.returncode, 0)
        self.assertIn("used      17% of the budget after 10 of 30 days", calm.stdout)
        fast = run("--slo", "99.9", "--events", "100000", "--bad", "200", "--day", "10")
        self.assertEqual(fast.returncode, 1)
        self.assertIn("empty on day 15", fast.stdout)

    def test_wrong_goal(self):
        self.assertEqual(run("--slo", "100").returncode, 2)


if __name__ == "__main__":
    unittest.main()
