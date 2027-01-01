# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import linux_look


def disk(blocks=1000, free=500, files=1000, files_free=900):
    return SimpleNamespace(f_blocks=blocks, f_bfree=free, f_bavail=free, f_frsize=4096, f_files=files, f_favail=files_free)


class LinuxLook(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_pressure(self):
        self.write("proc/pressure/cpu", "some avg10=1.00 avg60=2.00 avg300=1.00 total=5\n")
        self.write("proc/pressure/memory", "some avg10=60.0 avg60=55.00 avg300=9.0 total=5\nfull avg10=40.0 avg60=31.00 avg300=5.0 total=5\n")
        found = linux_look.look_pressure(self.root)
        self.assertEqual([f[0] for f in found], ["ok", "HIGH", "unknown"])
        self.assertIn("all of it 31%", found[1][2])

    def test_memory_uses_available_and_not_free(self):
        self.write("proc/meminfo", "MemTotal: 16000000 kB\nMemFree: 200000 kB\nMemAvailable: 9000000 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n")
        self.assertEqual(linux_look.look_memory(self.root)[0][0], "ok")
        self.write("proc/meminfo", "MemTotal: 16000000 kB\nMemFree: 200000 kB\nMemAvailable: 300000 kB\n")
        self.assertEqual(linux_look.look_memory(self.root)[0][0], "HIGH")

    def disks(self, mounts, stat):
        self.write("proc/mounts", mounts)
        return [(f[0], f[1]) for f in linux_look.look_disks(self.root, lambda place: stat)]

    def test_full_disk(self):
        self.assertEqual(self.disks("/dev/sda1 / ext4 rw,relatime 0 0\ntmpfs /run tmpfs rw 0 0\n", disk(free=0)), [("HIGH", "disk /")])

    def test_no_files_left_although_space_is_free(self):
        self.write("proc/mounts", "/dev/sda1 / ext4 rw 0 0\n")
        found = linux_look.look_disks(self.root, lambda place: disk(files_free=10))
        self.assertEqual([f[0] for f in found], ["ok", "HIGH"])
        self.assertIn("inodes", found[1][2])

    def test_read_only_and_network_storage(self):
        found = self.disks("/dev/sda1 /data ext4 ro,relatime 0 0\nnas:/x /mnt nfs4 rw 0 0\n", disk())
        self.assertEqual(found, [("ok", "disk /data"), ("MEDIUM", "disk /data"), ("unknown", "disk /mnt")])

    def test_hanging_processes(self):
        for number in range(6):
            self.write(f"proc/{100 + number}/stat", f"{100 + number} (my (odd) app) D 1 1 1")
        self.write("proc/7/stat", "7 (calm) S 1 1 1")
        level, _, text = linux_look.look_processes(self.root)[0]
        self.assertEqual(level, "HIGH")
        self.assertIn("my (odd) app", text)

    def test_load_shows_the_trend(self):
        self.write("proc/loadavg", "8.00 4.00 2.00 1/100 5\n")
        self.write("proc/cpuinfo", "processor\t: 0\nprocessor\t: 1\n")
        self.assertIn("8.00 on 2 cores, rising", linux_look.look_load(self.root)[0][2])


if __name__ == "__main__":
    unittest.main()
