# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from lag_compare import compare, main, read_table

HEAD = "GROUP  TOPIC  PARTITION  CURRENT-OFFSET  LOG-END-OFFSET  LAG  CONSUMER-ID  HOST  CLIENT-ID\n"


def table(*rows):
    """rows: (partition, committed, end, member)"""
    lines = [f"bill orders {p} {done} {end} {'-' if done == '-' else end - done} {who} {'-' if who == '-' else '/10.0.0.1'} {who}"
             for p, done, end, who in rows]
    return HEAD + "\n".join(lines) + "\n"


def findings(one, two, minutes=10):
    return compare(read_table(table(*one)), read_table(table(*two)), minutes)[1]


class Compare(unittest.TestCase):
    def test_reads_the_table(self):
        rows = read_table("\nSome warning line\n" + table((0, 5, 9, "c1"), (1, "-", 9, "c1")))
        self.assertEqual(rows[("bill", "orders", 0)], (5, 9, True))
        self.assertEqual(rows[("bill", "orders", 1)], (None, 9, True))

    def test_table_without_group_column(self):
        text = "TOPIC PARTITION CURRENT-OFFSET LOG-END-OFFSET LAG CONSUMER-ID HOST CLIENT-ID\nt 0 2 4 2 c /h c\n"
        self.assertEqual(read_table(text), {("", "t", 0): (2, 4, True)})

    def test_catching_up_is_fine(self):
        self.assertEqual(findings([(0, 0, 1000, "c")], [(0, 900, 1100, "c")]), [])

    def test_falling_behind(self):
        self.assertIn("behind by 50", findings([(0, 0, 100, "c")], [(0, 500, 1100, "c")])[0])

    def test_stuck(self):
        self.assertIn("nothing was committed", findings([(0, 10, 100, "c")], [(0, 10, 200, "c")])[0])

    def test_idle_topic_is_fine(self):
        self.assertEqual(findings([(0, 100, 100, "c")], [(0, 100, 100, "c")]), [])

    def test_no_owner_and_reset(self):
        self.assertIn("no consumer", findings([(0, 10, 100, "-")], [(0, 10, 100, "-")])[0])
        self.assertIn("went back", findings([(0, 90, 100, "c")], [(0, 10, 100, "c")])[0])

    def test_hot_partition(self):
        one = [(p, 0, 0, "c") for p in range(4)]
        two = [(0, 970, 970, "c")] + [(p, 10, 10, "c") for p in (1, 2, 3)]
        self.assertIn("97%", findings(one, two)[0])

    def test_exit_codes(self):
        def run(one, two, minutes="5"):
            with tempfile.TemporaryDirectory() as folder:
                paths = [Path(folder) / n for n in ("one", "two")]
                for path, text in zip(paths, (one, two)):
                    path.write_text(text, encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    return main([*map(str, paths), "--minutes", minutes])
        fine = table((0, 100, 100, "c"))
        self.assertEqual(run(fine, fine), 0)
        self.assertEqual(run(table((0, 1, 9, "c")), table((0, 1, 20, "c"))), 1)
        self.assertEqual(run("", fine), 2)
        self.assertEqual(run(fine, fine, "0"), 2)
        self.assertEqual(run(fine, table((0, 100, 100, "c"), (1, 1, 1, "c"))), 3)


if __name__ == "__main__":
    unittest.main()
