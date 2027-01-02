# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import audit

GOOD = {"id": "F-01", "title": "x", "status": "confirmed", "severity": "high", "file": "src/a.py", "line": 1, "attacker": "x", "path": "x",
        "missing": "x", "proof": "x", "against": "x", "fix": "x", "found_by": "one", "checked_by": "two"}


class AuditTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.write("src/a.py", "@app.get('/x')\ndef x(): db.execute('select ' + q)\n")
        self.write("src/b.py", "value = 1\n")
        self.write("node_modules/lib/index.js", "x")
        self.write("tests/test_a.py", "x = 1\n")
        self.audit = audit.Audit(self.root)
        self.data = self.audit.plan(12, 100, False)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def report(self, *findings):
        (self.root / ".audit" / "findings.json").write_text(json.dumps(findings), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = audit.report(self.audit, self.audit.load())
        return code, out.getvalue()

    def read_all(self):
        for unit in self.data["units"]:
            self.audit.read(unit["id"], "one", [])

    def test_other_peoples_code_and_tests_are_left_out_and_named(self):
        self.assertEqual([f for u in self.data["units"] for f in u["files"]], ["src/a.py", "src/b.py"])
        self.assertEqual(self.data["left_out"]["tests"], ["tests/test_a.py"])
        self.assertEqual(self.data["left_out"]["from others or generated"], ["node_modules/lib/index.js"])

    def test_nothing_read_is_never_complete(self):
        self.assertEqual(self.report()[0], 3)

    def test_everything_read_is_complete(self):
        self.read_all()
        self.assertEqual(self.report()[0], 0)

    def test_part_of_a_unit(self):
        self.assertEqual(self.audit.read("U-01", "one", ["src/a.py"]), ("partly reviewed", ["src/b.py"]))

    def test_changed_file_must_be_read_again(self):
        self.read_all()
        self.write("src/a.py", "changed = True\n")
        self.assertEqual(self.audit.unit_state(self.audit.load(), self.data["units"][0])[0], "changed since the review")

    def test_new_file_makes_it_incomplete(self):
        self.read_all()
        self.write("src/new.py", "x = 1\n")
        self.assertEqual(self.report()[0], 3)

    def test_a_large_file_is_not_forgotten(self):
        self.write("src/big.py", "x = 1\n" * 80000)
        self.write("src/page.cshtml", "@x")
        self.data = self.audit.plan(12, 100, False)
        self.assertIn("src/page.cshtml", [f for u in self.data["units"] for f in u["files"]])
        self.read_all()
        self.assertEqual(self.report()[0], 3)
        self.audit.read("large", "one", ["src/big.py"])
        self.assertEqual(self.report()[0], 0)

    def test_new_plan_keeps_old_reviews(self):
        self.read_all()
        data = self.audit.plan(12, 100, False)
        self.assertEqual(self.audit.unit_state(data, data["units"][0])[0], "reviewed")

    def test_serious_finding(self):
        self.read_all()
        self.assertEqual(self.report(GOOD)[0], 1)

    def test_bad_findings_are_named(self):
        self.read_all()
        for change, text in (({"checked_by": "one"}, "Somebody else"), ({"line": 99}, "line 99"), ({"file": "../x.py"}, "does not exist"),
                             ({"proof": ""}, "proof is missing"), ({"status": "needs proof"}, "only confirmed"), ({"status": "rejected", "severity": None}, "reason is missing")):
            self.assertIn(text, self.report({**GOOD, **change})[1])

    def test_risky_folder_comes_first(self):
        self.write("zoo/run.py", "import subprocess\n@app.post('/login')\ndef login(): subprocess.run(open('x').read(), password)\n" )
        for name in ("one", "two", "three"):
            self.write(f"plain/{name}.py", "x = 1\n")
        units = self.audit.plan(12, 100, False)["units"]
        self.assertIn("zoo/run.py", units[0]["files"])


if __name__ == "__main__":
    unittest.main()
