"""Tests for check_docs.py. Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0."""
import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_docs as cd  # noqa: E402


class CheckDocs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "b.md").write_text("# Hello World!\n## Same\n## Same\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def found(self, text, gone=()):
        page = self.root / "a.md"
        page.write_text(text, encoding="utf-8")
        return [message for _, message in cd.check_file(page, gone)]

    def test_good_links(self):
        self.assertEqual(self.found("# Top\n[x](b.md) [y](b.md#hello-world) [z](#top) [w](b.md#same-1)"), [])

    def test_missing_file_and_heading(self):
        self.assertEqual(self.found("[x](c.md)\n[y](b.md#nope)"), ["missing file: c.md", "missing heading: b.md#nope"])

    def test_outside_addresses_are_left_alone(self):
        self.assertEqual(self.found("[x](https://example.com/a) [m](mailto:a@example.com)"), [])

    def test_code_is_ignored_for_links(self):
        self.assertEqual(self.found("```\n[x](c.md)\n```\n`[y](d.md)`"), [])

    def test_old_words_are_found_in_code_too(self):
        self.assertEqual(self.found("```\nrun --old\n```", ["--old"]), ["old word: --old"])

    def test_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cd.main([str(self.root)]), 0)
            self.assertEqual(cd.main([str(self.root / "no")]), 2)
            self.found("[x](c.md)")
            self.assertEqual(cd.main([str(self.root)]), 1)


if __name__ == "__main__":
    unittest.main()
