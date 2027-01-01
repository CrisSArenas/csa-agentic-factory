# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import tempfile
import unittest
from pathlib import Path

import rules_check


def look(*lines, head="id,action,src,dst,service,hits,owner"):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "rules.csv"
        path.write_text("\n".join([head, *lines]), encoding="utf-8")
        rules, unknown = rules_check.read_rules(path)
    return [(kind, number) for kind, number, _ in rules_check.check(rules)], unknown


class RulesCheck(unittest.TestCase):
    def test_good_rules_are_quiet(self):
        found, unknown = look("1,allow,10.1.0.0/24,10.2.0.10,tcp/443,50,web", "2,deny,any,any,any,900,net")
        self.assertEqual((found, unknown), ([], set()))

    def test_open_administration(self):
        self.assertIn(("OPEN ADMIN", "1"), look("1,allow,any,203.0.113.20,tcp/3389,5,x")[0])
        self.assertIn(("OPEN ADMIN", "1"), look("1,allow,0.0.0.0/0,10.0.0.5,tcp/1-1024,5,x")[0])

    def test_open_website_is_fine(self):
        self.assertEqual(look("1,allow,any,203.0.113.20,tcp/443,5,x")[0], [])

    def test_any_to_any(self):
        self.assertIn(("ANY TO ANY", "7"), look("7,allow,any,any,any,5,x")[0])

    def test_rule_behind_a_wider_one(self):
        found = look("1,allow,10.0.0.0/8,any,any,5,x", "2,deny,10.1.0.0/16,10.2.0.0/16,tcp/22,0,x")[0]
        self.assertIn(("NEVER REACHED", "2"), found)
        self.assertNotIn(("NO HITS", "2"), found)

    def test_ports_are_compared(self):
        self.assertEqual(look("1,allow,10.1.0.0/24,10.2.0.1,tcp/80,5,x", "2,allow,10.1.0.0/24,10.2.0.1,tcp/443,5,x")[0], [])
        self.assertIn(("NEVER REACHED", "2"), look("1,allow,10.1.0.0/24,10.2.0.1,tcp/8000-8100,5,x", "2,allow,10.1.0.7,10.2.0.1,tcp/8080,5,x")[0])

    def test_double(self):
        self.assertIn(("DOUBLE", "2"), look("1,allow,10.1.0.0/24,10.2.0.1,tcp/80,5,x", "2,allow,10.1.0.0/24,10.2.0.1,tcp/80,0,x")[0])

    def test_several_sources_must_all_be_covered(self):
        rules = ("1,allow,10.1.0.0/24,10.2.0.1,tcp/80,5,x", "2,allow,10.1.0.5;10.9.0.5,10.2.0.1,tcp/80,5,x")
        self.assertEqual(look(*rules)[0], [])

    def test_no_hits_and_no_owner(self):
        self.assertEqual(look("1,allow,10.1.0.0/24,10.2.0.1,tcp/80,0,")[0], [("NO HITS", "1"), ("NO OWNER", "1")])

    def test_names_are_reported_as_not_understood(self):
        self.assertEqual(look("1,allow,shop-web,shop-db,tcp/5432,5,x")[1], {"shop-web", "shop-db"})

    def test_missing_columns(self):
        with self.assertRaises(ValueError):
            look("1,allow", head="id,action")


if __name__ == "__main__":
    unittest.main()
