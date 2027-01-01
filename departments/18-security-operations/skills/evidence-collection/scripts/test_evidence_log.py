# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import json
import tempfile
import unittest
from pathlib import Path

import evidence_log


class EvidenceLog(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        (self.folder / "a.log").write_text("one", encoding="utf-8")
        (self.folder / "sub").mkdir()
        (self.folder / "sub" / "b.bin").write_bytes(b"\x00\x01")
        evidence_log.add(self.folder, "L. Meyer", "srv-1")

    def lines(self):
        return (self.folder / evidence_log.LOG).read_text(encoding="utf-8").splitlines()

    def test_unchanged(self):
        self.assertEqual(evidence_log.verify(self.folder), [])
        self.assertEqual(len(self.lines()), 2)

    def test_second_add_takes_only_new_files(self):
        (self.folder / "c.txt").write_text("three", encoding="utf-8")
        self.assertEqual([e["file"] for e in evidence_log.add(self.folder, "x", "y")], ["c.txt"])
        self.assertEqual(evidence_log.verify(self.folder), [])

    def test_changed_missing_new(self):
        (self.folder / "a.log").write_text("two", encoding="utf-8")
        (self.folder / "sub" / "b.bin").unlink()
        (self.folder / "d").write_text("", encoding="utf-8")
        self.assertEqual(evidence_log.verify(self.folder), ["changed   a.log", "missing   sub/b.bin", "not in the list   d"])

    def test_changed_list_is_noticed(self):
        first, second = self.lines()
        entry = json.loads(first)
        entry["who"] = "somebody else"
        (self.folder / evidence_log.LOG).write_text(json.dumps(entry) + "\n" + second + "\n", encoding="utf-8")
        self.assertIn("line 1", evidence_log.verify(self.folder)[0])

    def test_removed_line_is_noticed(self):
        (self.folder / evidence_log.LOG).write_text(self.lines()[1] + "\n", encoding="utf-8")
        self.assertTrue(any("line before it is missing" in p for p in evidence_log.verify(self.folder)))


if __name__ == "__main__":
    unittest.main()
