"""Tests for compare_runs.py. Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare_runs as cr  # noqa: E402


class CompareRuns(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def write(self, name, rows):
        path = os.path.join(self.folder.name, name)
        with open(path, "w", encoding="utf-8") as out:
            out.write("\n".join(r if isinstance(r, str) else json.dumps(r) for r in rows))
        return path

    def run_main(self, *paths):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cr.main(list(paths))
        return code, out.getvalue(), err.getvalue()

    def test_coin_chance_known_values(self):
        self.assertEqual(cr.coin_chance(0, 0), 1.0)
        self.assertEqual(cr.coin_chance(5, 5), 1.0)
        self.assertAlmostEqual(cr.coin_chance(14, 2), 0.0042, places=4)
        self.assertAlmostEqual(cr.coin_chance(14, 5), 0.0636, places=4)
        self.assertEqual(cr.coin_chance(2, 14), cr.coin_chance(14, 2))

    def test_majority_of_repeats_decides(self):
        path = self.write("a", [{"id": "x", "pass": True}, {"id": "x", "pass": True}, {"id": "x", "pass": False},
                                {"id": "y", "pass": True}, {"id": "y", "pass": False}])
        data = cr.load(path)
        self.assertGreater(data["x"][1], 0.5)
        self.assertEqual(data["y"][1], 0.5)
        result = cr.compare(data, data)["ALL"]
        self.assertEqual((result["cases"], result["old"]), (2, 1))

    def test_group_can_be_worse_while_all_is_better(self):
        old = self.write("old", [{"id": "a", "group": "day", "pass": False}, {"id": "b", "group": "day", "pass": False},
                                 {"id": "c", "group": "money", "pass": True}])
        new = self.write("new", [{"id": "a", "group": "day", "pass": True}, {"id": "b", "group": "day", "pass": True},
                                 {"id": "c", "group": "money", "pass": False}])
        result = cr.compare(cr.load(old), cr.load(new))
        self.assertGreater(result["ALL"]["new"], result["ALL"]["old"])
        self.assertEqual(result["money"]["worse"], ["c"])
        code, out, _ = self.run_main(old, new)
        self.assertEqual(code, 0)
        self.assertIn("read these first: c", out)

    def test_cases_in_one_run_only_are_named(self):
        old = self.write("old", [{"id": "a", "pass": True}, {"id": "b", "pass": True}])
        new = self.write("new", [{"id": "a", "pass": True}])
        code, out, _ = self.run_main(old, new)
        self.assertEqual(code, 0)
        self.assertIn("NOTE 1 cases", out)

    def test_bad_input_is_an_error(self):
        good = self.write("good", [{"id": "a", "pass": True}])
        for rows in (["not json"], [{"id": "a"}], [{"id": "a", "pass": "yes"}], ["[1]"], []):
            code, _, err = self.run_main(good, self.write("bad", rows))
            self.assertEqual(code, 2, rows)
            self.assertIn("ERROR", err)
        self.assertEqual(self.run_main(good, good + ".missing")[0], 2)


if __name__ == "__main__":
    unittest.main()
