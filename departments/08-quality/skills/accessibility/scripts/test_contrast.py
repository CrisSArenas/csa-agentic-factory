"""Tests for contrast.py. Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0."""
import contextlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contrast as ct  # noqa: E402


def quiet(*args):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return ct.main(list(args))


class Contrast(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(ct.contrast("#000", "#ffffff"), 21.0, places=2)

    def test_same_color_is_1(self):
        self.assertAlmostEqual(ct.contrast("#123456", "#123456"), 1.0)

    def test_order_does_not_matter(self):
        self.assertEqual(ct.contrast("#777", "#fff"), ct.contrast("#fff", "#777"))

    def test_known_border_grays(self):
        self.assertEqual(quiet("#767676", "#ffffff"), 0)
        self.assertEqual(quiet("#777777", "#ffffff"), 1)

    def test_wrong_input(self):
        self.assertEqual(quiet("red", "#fff"), 2)
        self.assertEqual(quiet("#fff"), 2)


if __name__ == "__main__":
    unittest.main()
