# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

import plan_check


def item(kind, actions, before=None, after=None, name="x", **more):
    return {"address": f"{kind}.{name}", "type": kind, "mode": "managed", "change": {"actions": actions, "before": before, "after": after, **more}}


def levels(*items, allowed=(), **plan):
    found, _ = plan_check.check({"resource_changes": list(items), **plan}, allowed)
    return [f[0] for f in found]


class PlanCheck(unittest.TestCase):
    def test_destroyed_database_is_critical(self):
        self.assertEqual(levels(item("aws_db_instance", ["delete"], {}, None)), ["CRITICAL"])

    def test_data_of_other_providers(self):
        for kind in ("azurerm_postgresql_flexible_server", "azurerm_mssql_server", "google_bigquery_dataset", "google_filestore_instance", "aws_secretsmanager_secret"):
            self.assertEqual(levels(item(kind, ["delete"], {}, None)), ["CRITICAL"], kind)

    def test_destroyed_rule_is_not(self):
        self.assertEqual(levels(item("azurerm_postgresql_flexible_server_firewall_rule", ["delete"], {}, None)), ["MEDIUM"])
        self.assertEqual(levels(item("aws_s3_bucket_policy", ["delete"], {}, None)), ["MEDIUM"])

    def test_replacement_names_the_reason(self):
        found, numbers = plan_check.check({"resource_changes": [item("aws_ebs_volume", ["delete", "create"], {}, {}, replace_paths=[["availability_zone"]])]})
        self.assertIn("availability_zone", found[0][2])
        self.assertEqual(numbers["replace"], 1)

    def test_open_to_the_world_only_for_entering(self):
        rule = {"ingress": [{"cidr_blocks": ["0.0.0.0/0"]}]}
        self.assertEqual(levels(item("aws_security_group", ["update"], {"ingress": []}, rule)), ["HIGH"])
        self.assertEqual(levels(item("aws_security_group", ["create"], None, {"egress": [{"cidr_blocks": ["0.0.0.0/0"]}]})), [])
        self.assertEqual(levels(item("aws_security_group", ["update"], rule, rule)), [])
        self.assertEqual(levels(item("aws_route", ["create"], None, {"destination_cidr_block": "0.0.0.0/0"})), [])

    def test_protection_switched_off(self):
        self.assertEqual(levels(item("aws_db_instance", ["update"], {"deletion_protection": True}, {"deletion_protection": False})), ["HIGH"])

    def test_wide_rights(self):
        policy = {"policy": '{"Statement":[{"Effect":"Allow","Action":"*","Resource":"*"}]}'}
        self.assertEqual(levels(item("aws_iam_policy", ["create"], None, policy)), ["HIGH"])
        self.assertEqual(levels(item("aws_iam_policy", ["create"], None, {"policy": '{"Action":"s3:GetObject"}'})), [])

    def test_allowed_and_drift(self):
        gone = item("aws_db_instance", ["delete"], {}, None, name="old")
        self.assertEqual(levels(gone, allowed=["aws_db_instance.old"]), ["ok"])
        self.assertEqual(levels(resource_drift=[item("aws_instance", ["update"], {}, {})]), ["MEDIUM"])

    def test_nothing_to_do(self):
        self.assertEqual(levels(item("aws_db_instance", ["no-op"], {}, {})), [])


if __name__ == "__main__":
    unittest.main()
