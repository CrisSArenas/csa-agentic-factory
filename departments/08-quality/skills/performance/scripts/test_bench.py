# CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
import os
import sys
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench  # noqa: E402


def fake_clock(values):
    it = iter(values)
    return lambda: next(it)


class BenchTest(unittest.TestCase):
    def test_warmup_is_not_counted(self):
        clock = fake_clock([0, 9, 10, 11, 20, 22])
        ok = lambda *a, **k: types.SimpleNamespace(returncode=0)
        self.assertEqual(bench.measure(["x"], 2, 1, clock, ok), [1, 2])

    def test_failed_command_is_an_error(self):
        bad = lambda *a, **k: types.SimpleNamespace(returncode=3)
        with self.assertRaises(RuntimeError):
            bench.measure(["x"], 3, 0, fake_clock(range(99)), bad)

    def test_faster_only_when_ranges_do_not_touch(self):
        change, verdict = bench.compare([10, 11, 12], [5, 5.5, 6])
        self.assertEqual(verdict, "faster")
        self.assertAlmostEqual(change, -50.0)

    def test_overlap_is_not_clear(self):
        self.assertIn("not clear", bench.compare([10, 11, 15], [9, 10, 12])[1])

    def test_slower(self):
        self.assertEqual(bench.compare([1, 1, 1], [2, 2, 2])[1], "slower")


if __name__ == "__main__":
    unittest.main()
