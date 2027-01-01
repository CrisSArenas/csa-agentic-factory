# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

import config_check

CONFIG = """hostname sw-01
ntp server 10.20.99.5
!
interface GigabitEthernet1/0/1
 description Desk 4
 switchport mode access
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description Desk 5
 switchport   mode access
interface GigabitEthernet1/0/48
 description UPLINK core
 switchport mode trunk
!
line vty 0 4
 transport input telnet
"""
RULES = {"must": ["ntp server 10.20.99.5", "logging host 10.20.99.7"], "forbidden": ["transport input telnet"],
         "interfaces": [{"if_contains": "switchport mode access", "must": ["spanning-tree bpduguard enable"]}]}


class ConfigCheck(unittest.TestCase):
    def test_findings(self):
        self.assertEqual(config_check.check(CONFIG, RULES), [
            ("missing: logging host 10.20.99.7", ""), ("forbidden: transport input telnet", ""),
            ("interface, missing: spanning-tree bpduguard enable", "GigabitEthernet1/0/2")])

    def test_exception(self):
        self.assertNotIn(("forbidden: transport input telnet", ""), config_check.check(CONFIG, RULES, ["transport input telnet"]))

    def test_text_must_be_a_complete_word(self):
        self.assertFalse(config_check.fits("ntp server 10.20.99.5", "ntp server 10.20.99.55"))
        self.assertTrue(config_check.fits("ntp server 10.20.99.5", "ntp server 10.20.99.5 prefer"))

    def test_regular_expression(self):
        rules = {"forbidden": [r"re:^switchport trunk allowed vlan (?!add|remove)"]}
        self.assertEqual(len(config_check.check("interface Gi1\n switchport trunk allowed vlan 50\n", rules)), 1)
        self.assertEqual(config_check.check("interface Gi1\n switchport trunk allowed vlan add 50\n", rules), [])

    def test_uplink_can_be_left_out(self):
        rules = {"interfaces": [{"if_contains": "re:^description", "unless_contains": "description UPLINK", "must": ["switchport mode access"]}]}
        self.assertEqual(config_check.check(CONFIG, rules), [])

    def test_secrets_are_found_and_removed_ones_are_quiet(self):
        text = "username admin secret 5 $1$abcd$xyz\nsnmp-server community <removed> RO\nsnmp-server community public RO\nservice password-encryption\n"
        self.assertEqual(config_check.secrets(text), [1, 3])

    def test_rules_must_make_sense(self):
        for bad in ({}, {"interfaces": [{"must": ["x"]}]}):
            with self.assertRaises(ValueError):
                config_check.check_rules(bad)


if __name__ == "__main__":
    unittest.main()
