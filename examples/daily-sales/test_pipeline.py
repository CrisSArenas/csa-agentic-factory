# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import sqlite3
import unittest

from pipeline import HERE, load, prepare, read_day

DAY = "2026-05-01"


class DailySales(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        prepare(self.db)
        self.rows = read_day(HERE / "sales.csv", DAY)

    def table(self):
        return self.db.execute("select store, orders, amount_cents from daily_sales order by store").fetchall()

    def test_totals_are_right(self):
        self.assertEqual(load(self.db, self.rows, DAY), (3, 3))
        self.assertEqual(self.table(), [("Lima", 2, 3550), ("Quito", 1, 9990)])

    def test_second_run_changes_nothing(self):
        load(self.db, self.rows, DAY)
        first = self.table()
        load(self.db, self.rows, DAY)
        self.assertEqual(self.table(), first)
        self.assertEqual(self.db.execute("select count(*) from rejected").fetchone(), (3,))

    def test_bad_rows_keep_their_reason(self):
        load(self.db, self.rows, DAY)
        reasons = dict(self.db.execute("select order_id, reason from rejected"))
        self.assertEqual(reasons, {"1003": "repeated order", "1004": "negative amount", "1005": "missing store"})

    def test_empty_day_is_an_error_and_keeps_old_data(self):
        load(self.db, self.rows, DAY)
        before = self.table()
        with self.assertRaises(ValueError):
            load(self.db, [], DAY)
        self.assertEqual(self.table(), before)


if __name__ == "__main__":
    unittest.main()
