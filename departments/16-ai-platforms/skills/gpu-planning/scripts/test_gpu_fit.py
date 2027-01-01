# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import gpu_fit


def run(*arguments):
    return subprocess.run([sys.executable, "-B", gpu_fit.__file__, *arguments], capture_output=True, text=True)


SHAPE = ["--layers", "40", "--kv-heads", "8", "--head-size", "128"]


class GpuFit(unittest.TestCase):
    def test_bytes_for_a_token(self):
        self.assertEqual(gpu_fit.kv_bytes(40, 8, 128), 163840)
        self.assertEqual(gpu_fit.kv_bytes(40, 8, 128, 8), 81920)

    def test_plan(self):
        result = gpu_fit.plan(24, 8, 163840, 6500, 12, 80)
        self.assertAlmostEqual(result["weights"], 24)
        self.assertAlmostEqual(result["kv"], 12.78, 2)
        self.assertEqual(result["most_users"], 43)

    def test_fits_and_does_not(self):
        self.assertEqual(run("--params", "24", "--bits", "8", "--gpu-gb", "80", "--context", "6500", "--users", "12", *SHAPE).returncode, 0)
        self.assertEqual(run("--params", "24", "--bits", "8", "--gpu-gb", "80", "--context", "6500", "--users", "60", *SHAPE).returncode, 1)
        self.assertIn("weights alone", run("--params", "70", "--gpu-gb", "24", *SHAPE).stdout)

    def test_config(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "config.json"
            path.write_text(json.dumps({"text_config": {"num_hidden_layers": 32, "num_attention_heads": 32, "num_key_value_heads": 8, "hidden_size": 4096, "max_position_embeddings": 4096}}), encoding="utf-8")
            self.assertEqual(gpu_fit.from_config(path)["head_size"], 128)
            self.assertIn("at most 4,096", run("--config", str(path), "--params", "8", "--gpu-gb", "80").stdout)
            path.write_text("{}", encoding="utf-8")
            self.assertEqual(run("--config", str(path), "--params", "8", "--gpu-gb", "80").returncode, 2)

    def test_uneven_cards(self):
        self.assertIn("evenly by 3", run("--params", "24", "--bits", "8", "--gpu-gb", "80", "--gpus", "3", *SHAPE).stdout)


if __name__ == "__main__":
    unittest.main()
