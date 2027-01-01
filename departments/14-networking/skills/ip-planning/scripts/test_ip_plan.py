# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import ipaddress
import tempfile
import unittest
from pathlib import Path

import ip_plan


def plan(text):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "plan.csv"
        path.write_text("cidr,name,owner,parent\n" + text, encoding="utf-8")
        return ip_plan.read_plan(path)


class IpPlan(unittest.TestCase):
    def pairs(self, text):
        return [(str(a["net"]), str(b["net"])) for a, b in ip_plan.overlaps(plan(text)[0])]

    def test_same_and_partly_overlapping(self):
        text = "10.0.0.0/16,a,,\n10.0.0.0/16,b,,\n10.1.0.0/16,c,,\n10.1.0.0/20,d,,\n10.2.0.0/16,e,,\n"
        self.assertEqual(self.pairs(text), [("10.0.0.0/16", "10.0.0.0/16"), ("10.1.0.0/16", "10.1.0.0/20")])

    def test_child_in_parent_is_fine_over_two_levels(self):
        text = "10.0.0.0/8,all,,\n10.32.0.0/16,shop,,10.0.0.0/8\n10.32.0.0/20,zone a,,10.32.0.0/16\n"
        self.assertEqual(self.pairs(text), [])

    def test_two_children_that_overlap(self):
        text = "10.0.0.0/16,all,,\n10.0.0.0/20,a,,10.0.0.0/16\n10.0.8.0/21,b,,10.0.0.0/16\n"
        self.assertEqual(self.pairs(text), [("10.0.0.0/20", "10.0.8.0/21")])

    def test_wrong_border_shows_the_right_one(self):
        _, problems = plan("10.1.5.0/22,x,,\n")
        self.assertIn("10.1.4.0/22", problems[0])

    def test_child_outside_its_parent(self):
        _, problems = plan("10.9.0.0/24,x,,10.1.0.0/16\n")
        self.assertIn("does not lie in its parent", problems[0])

    def test_warnings(self):
        ranges, _ = plan("192.168.1.0/24,office,,\n8.8.8.0/24,odd,,\n203.0.113.0/24,doc,,\n2001:470:1::/80,small,,\n10.0.0.0/16,cloud,,\n")
        kinds = [line.split()[0] for line in ip_plan.warnings(ranges)]
        self.assertEqual(kinds, ["HOME", "PUBLIC", "EXAMPLE", "IPV6"])

    def test_free_blocks_jump_over_used_ones(self):
        ranges, _ = plan("10.0.0.0/14,all,,\n10.0.0.0/20,a,,10.0.0.0/14\n10.0.16.0/24,b,,10.0.0.0/14\n10.0.48.0/20,c,,10.0.0.0/14\n")
        free = ip_plan.free_blocks(ranges, ipaddress.ip_network("10.0.0.0/14"), 20, 3)
        self.assertEqual([str(n) for n in free], ["10.0.32.0/20", "10.0.64.0/20", "10.0.80.0/20"])

    def test_full_block_and_large_ipv6(self):
        ranges, _ = plan("10.0.0.0/25,a,,\n10.0.0.128/25,b,,\n")
        self.assertEqual(ip_plan.free_blocks(ranges, ipaddress.ip_network("10.0.0.0/24"), 26, 5), [])
        self.assertEqual(len(ip_plan.free_blocks([], ipaddress.ip_network("fd00::/8"), 64, 2)), 2)


if __name__ == "__main__":
    unittest.main()
