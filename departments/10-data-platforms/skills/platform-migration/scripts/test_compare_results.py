# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import os
import tempfile
import unittest

from compare_results import compare_value, main

HEAD = "table,slice,metric,value\n"


class CompareResults(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def file(self, name, text):
        path = os.path.join(self.folder.name, name)
        with open(path, "w", encoding="utf-8", newline="") as file:
            file.write(text)
        return path

    def run_it(self, old, new, *options):
        """Return (exit code, text)."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([self.file("old.csv", old), self.file("new.csv", new), *options])
        return code, out.getvalue() + err.getvalue()

    def test_equal_files(self):
        code, text = self.run_it(HEAD + "orders,d1,rows,10\n", HEAD + "orders,d1,rows,10\n")
        self.assertEqual(code, 0)
        self.assertIn("1 same", text)

    def test_other_way_to_write_the_same(self):
        new = "\ufeffTABLE,SLICE,METRIC,VALUE\r\nORDERS,d1,SUM_AMOUNT,1.05E+2\r\nORDERS,d1,MAX_X,\r\n"
        old = HEAD + "orders,d1,sum_amount,105.00\norders,d1,max_x,NULL\n"
        self.assertEqual(self.run_it(old, new)[0], 0)

    def test_difference_is_new_minus_old(self):
        code, text = self.run_it(HEAD + "orders,d1,rows,10\n", HEAD + "orders,d1,rows,8\n")
        self.assertEqual(code, 1)
        self.assertIn("difference -2", text)

    def test_large_numbers_keep_every_digit(self):
        self.assertEqual(compare_value("12345678901234567890.01", "12345678901234567890.02")[0], "DIFFERENT")

    def test_empty_is_not_zero(self):
        self.assertEqual(compare_value("0", "NULL")[0], "DIFFERENT")

    def test_text_keeps_capital_letters(self):
        self.assertEqual(compare_value("Berlin", "berlin")[0], "DIFFERENT")

    def test_not_a_number_is_compared_as_text(self):
        self.assertEqual(compare_value("NaN", "NaN")[0], "SAME")
        self.assertEqual(compare_value("NaN", "1")[0], "DIFFERENT")

    def test_tolerances(self):
        old = HEAD + "orders,d1,sum_margin,100.00\norders,d1,avg_price,200\n"
        new = HEAD + "orders,d1,sum_margin,100.01\norders,d1,avg_price,200.2\n"
        self.assertEqual(self.run_it(old, new)[0], 1)
        code, text = self.run_it(old, new, "--tolerance", "sum_margin=0.01", "--tolerance", "avg_price=0.1%")
        self.assertEqual(code, 0)
        self.assertIn("2 close", text)

    def test_tolerance_for_an_unknown_metric_stops(self):
        code, text = self.run_it(HEAD + "o,d1,rows,1\n", HEAD + "o,d1,rows,1\n", "--tolerance", "row=1")
        self.assertEqual(code, 2)
        self.assertIn("does not exist", text)

    def test_one_side_only_is_incomplete(self):
        code, text = self.run_it(HEAD + "o,d1,rows,1\no,d2,rows,1\n", HEAD + "o,d1,rows,1\n")
        self.assertEqual(code, 3)
        self.assertIn("ONLY OLD", text)

    def test_a_difference_is_worse_than_a_missing_number(self):
        self.assertEqual(self.run_it(HEAD + "o,d1,rows,1\no,d2,rows,1\n", HEAD + "o,d1,rows,2\n")[0], 1)

    def test_accepted_only_while_the_difference_stays(self):
        accepted = self.file("accepted.csv", "table,slice,metric,difference,reason\no,d1,sum_tax,-0.02,Signed by finance\n")
        old = HEAD + "o,d1,sum_tax,5.00\n"
        code, text = self.run_it(old, HEAD + "o,d1,sum_tax,4.98\n", "--accepted", accepted)
        self.assertEqual(code, 0)
        self.assertIn("1 accepted", text)
        self.assertEqual(self.run_it(old, HEAD + "o,d1,sum_tax,4.90\n", "--accepted", accepted)[0], 1)

    def test_accepted_needs_a_reason(self):
        accepted = self.file("accepted.csv", "table,slice,metric,difference,reason\no,d1,sum_tax,-0.02,\n")
        self.assertEqual(self.run_it(HEAD + "o,d1,sum_tax,5\n", HEAD + "o,d1,sum_tax,5\n", "--accepted", accepted)[0], 2)

    def test_bad_input_never_looks_like_success(self):
        good = HEAD + "o,d1,rows,1\n"
        for bad in ("", HEAD, "table,slice,value\no,d1,1\n", HEAD + "o,d1,rows\n", HEAD + "o,d1,rows,1,2\n",
                    HEAD + "o,d1,rows,1\nO,d1,ROWS,1\n"):
            with self.subTest(bad=bad):
                self.assertEqual(self.run_it(good, bad)[0], 2)

    def test_missing_file(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([self.file("old.csv", HEAD + "o,d1,rows,1\n"), "does-not-exist.csv"]), 2)

    def test_show_limits_the_list_but_not_the_count(self):
        old = HEAD + "".join(f"o,d{i},rows,1\n" for i in range(5))
        new = HEAD + "".join(f"o,d{i},rows,2\n" for i in range(5))
        text = self.run_it(old, new, "--show", "2")[1]
        self.assertIn("and 3 more", text)
        self.assertIn("5 different", text)


if __name__ == "__main__":
    unittest.main()
