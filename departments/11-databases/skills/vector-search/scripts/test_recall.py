# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from recall import main, measure, read_ids, recall


class Formula(unittest.TestCase):
    def test_half_found(self):
        self.assertEqual(recall(["a", "b", "c", "d"], ["a", "x", "c", "y"], 4), 0.5)

    def test_order_inside_k_does_not_matter(self):
        self.assertEqual(recall(["a", "b"], ["b", "a"], 2), 1.0)

    def test_a_hit_after_k_does_not_count(self):
        self.assertEqual(recall(["a", "b"], ["a", "x", "b"], 2), 0.5)

    def test_exact_search_with_fewer_than_k_rows(self):
        self.assertEqual(recall(["a", "b"], ["a", "b"], 10), 1.0)

    def test_index_mode_uses_only_the_first_k_of_the_truth(self):
        self.assertEqual(recall(["a", "b", "c", "d"], ["a", "b"], 2), 1.0)

    def test_rated_mode_uses_all_good_ids(self):
        self.assertEqual(recall(["a", "b", "c", "d"], ["a", "b"], 2, rated=True), 0.5)

    def test_no_truth_is_not_zero(self):
        self.assertIsNone(recall([], ["a"], 10))


class Queries(unittest.TestCase):
    def test_query_without_results_counts_as_zero(self):
        values, unknown = measure({"q1": ["a"], "q2": ["b"]}, {"q1": ["a"]}, 1)
        self.assertEqual((values, unknown), ({"q1": 1.0, "q2": 0.0}, []))

    def test_query_without_truth_is_reported(self):
        values, unknown = measure({"q1": ["a"], "q2": []}, {"q1": ["a"], "q3": ["z"]}, 1)
        self.assertEqual((values, unknown), ({"q1": 1.0}, ["q2", "q3"]))


class Files(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def write(self, name, text, encoding="utf-8"):
        path = self.folder / name
        path.write_text(text, encoding=encoding)
        return str(path)

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(args))
        return code, out.getvalue() + err.getvalue()

    def test_csv_order_rank_and_duplicates(self):
        self.assertEqual(read_ids(self.write("a.csv", "query,id\nq1,b\nq1,a\nq1,b\n")), {"q1": ["b", "a"]})
        ranked = self.write("b.csv", "query,id,rank\nq1,late,10\nq1,first,1\nq1,second,2\n")
        self.assertEqual(read_ids(ranked), {"q1": ["first", "second", "late"]})

    def test_csv_saved_by_a_spreadsheet(self):
        self.assertEqual(read_ids(self.write("a.csv", "query,id\nq1,7\n", "utf-8-sig")), {"q1": ["7"]})

    def test_numbers_in_jsonl_fit_text_in_csv(self):
        truth = self.write("t.jsonl", '{"query": 1, "ids": [7, 8]}\n')
        found = self.write("f.csv", "query,id\n1,8\n1,7\n")
        code, text = self.run_main("--truth", truth, "--found", found, "--k", "2", "--min", "1")
        self.assertEqual(code, 0, text)
        self.assertIn("recall@2: 1.000  over 1 queries", text)

    def test_a_good_mean_does_not_hide_a_bad_group(self):
        truth = self.write("t.csv", "query,id\n" + "".join(f"q{i},a\n" for i in range(10)))
        found = self.write("f.csv", "query,id\n" + "".join(f"q{i},{'a' if i else 'x'}\n" for i in range(10)))
        groups = self.write("g.csv", "query,group\n" + "".join(f"q{i},{'large' if i else 'small'}\n" for i in range(10)))
        args = ("--truth", truth, "--found", found, "--k", "1", "--min", "0.9")
        self.assertEqual(self.run_main(*args)[0], 0)
        code, text = self.run_main(*args, "--groups", groups)
        self.assertEqual(code, 1)
        self.assertIn("small: 0.000", text)
        self.assertIn("BELOW 0.9: group small", text)

    def test_missing_truth_gives_incomplete(self):
        truth = self.write("t.csv", "query,id\nq1,a\n")
        found = self.write("f.csv", "query,id\nq1,a\nq2,b\n")
        code, text = self.run_main("--truth", truth, "--found", found, "--k", "1")
        self.assertEqual(code, 3)
        self.assertIn("NOT MEASURED: 1 queries without a truth: q2", text)

    def test_bad_input_could_not_run(self):
        good = self.write("t.csv", "query,id\nq1,a\n")
        for bad in (self.write("h.csv", "question,id\nq1,a\n"), self.write("e.csv", "query,id\nq1,\n"),
                    self.write("j.jsonl", "not json\n"), self.write("l.jsonl", '{"query": "q1", "ids": "ab"}\n'),
                    str(self.folder / "missing.csv")):
            code, text = self.run_main("--truth", bad, "--found", good)
            self.assertEqual(code, 2, bad)
            self.assertIn("COULD NOT RUN", text)
        self.assertEqual(self.run_main("--truth", good, "--found", good, "--k", "0")[0], 2)
        self.assertEqual(self.run_main("--truth", self.write("z.csv", "query,id\n"), "--found", good)[0], 2)


if __name__ == "__main__":
    unittest.main()
