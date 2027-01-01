# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from project_check import check_models, main, slowest


def model(name, parents=("model.shop.stg_orders",), code="select 1", package="shop", **config):
    config.setdefault("materialized", "table")
    return f"model.{package}.{name}", {
        "resource_type": "model", "name": name, "package_name": package, "language": "sql",
        "raw_code": code, "config": config, "depends_on": {"nodes": list(parents)}}


def unique_test(uid):
    return f"test.shop.unique_{uid}", {"resource_type": "test", "attached_node": uid, "test_metadata": {"name": "unique"}}


def manifest(*items, sources=None, tested=True):
    nodes = dict(items)
    if tested:
        nodes.update(unique_test(uid) for uid in list(nodes))
    return {"metadata": {"project_name": "shop"}, "nodes": nodes, "sources": sources or {}}


def problems(data):
    return [(level, text) for level, _, text in check_models(data)]


class Models(unittest.TestCase):
    def test_clean_model_is_quiet(self):
        self.assertEqual(problems(manifest(model("orders"))), [])

    def test_incremental_without_key_is_high(self):
        found = problems(manifest(model("f", materialized="incremental", on_schema_change="fail")))
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0][0], "HIGH")

    def test_incremental_with_key_is_quiet(self):
        self.assertEqual(problems(manifest(model("f", materialized="incremental", unique_key="id", on_schema_change="fail"))), [])

    def test_range_strategy_needs_no_key(self):
        data = manifest(model("f", materialized="incremental", incremental_strategy="insert_overwrite", on_schema_change="fail"))
        self.assertEqual(problems(data), [])

    def test_append_is_medium_even_with_a_key(self):
        data = manifest(model("f", materialized="incremental", incremental_strategy="append", unique_key="id", on_schema_change="fail"))
        self.assertEqual([level for level, _ in problems(data)], ["MEDIUM"])

    def test_microbatch_parent_without_event_time(self):
        good = model("events", event_time="at")
        plain = model("customers")
        batch = model("f", parents=(good[0], plain[0]), materialized="incremental", incremental_strategy="microbatch",
                      full_refresh=False, on_schema_change="fail")
        found = problems(manifest(good, plain, batch))
        self.assertEqual(len(found), 1)
        self.assertIn("customers", found[0][1])

    def test_missing_uniqueness_test(self):
        self.assertIn("uniqueness", problems(manifest(model("orders"), tested=False))[0][1])

    def test_source_next_to_model(self):
        data = manifest(model("orders", parents=("source.shop.erp.orders", "model.shop.stg_x")))
        self.assertIn("raw sources and models", problems(data)[0][1])

    def test_fixed_table_name(self):
        data = manifest(model("orders", parents=(), code="select *\nfrom prod.raw.orders"))
        self.assertIn("no ref()", problems(data)[0][1])

    def test_models_of_packages_are_ignored(self):
        self.assertEqual(problems(manifest(model("x", package="other"), tested=False)), [])


class Results(unittest.TestCase):
    def test_share_and_failures(self):
        slow, bad = slowest({"results": [
            {"unique_id": "model.shop.a", "execution_time": 30, "status": "success"},
            {"unique_id": "model.shop.b", "execution_time": 10, "status": "error"},
            {"unique_id": "test.shop.t", "execution_time": 99, "status": "pass"}]})
        self.assertEqual(slow[0], (30, 0.75, "model.shop.a"))
        self.assertEqual(bad, [("error", "model.shop.b")])


class Program(unittest.TestCase):
    def run_main(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "manifest.json"
            path.write_text(text, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return main([str(path)])

    def test_exit_codes(self):
        self.assertEqual(self.run_main(json.dumps(manifest(model("orders")))), 0)
        self.assertEqual(self.run_main(json.dumps(manifest(model("orders"), tested=False))), 1)
        self.assertEqual(self.run_main("{}"), 2)
        self.assertEqual(self.run_main("not json"), 2)


if __name__ == "__main__":
    unittest.main()
