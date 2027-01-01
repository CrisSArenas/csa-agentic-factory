#!/usr/bin/env python3
"""Install everything into an empty folder, and compare it with the departments.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Install(unittest.TestCase):
    def install(self, agent, skills):
        with tempfile.TemporaryDirectory() as target:
            done = subprocess.run([sys.executable, str(ROOT / "tools" / "factory.py"), "install", "--to", target,
                                   "--departments", "all", "--agent", agent], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            self.assertEqual(done.returncode, 0, done.stdout.decode("utf-8", "replace"))
            home = Path(target) / skills
            for source in (ROOT / "departments").glob("*/skills/*/**/*"):
                name = source.relative_to(source.parents[len(source.parts) - len(ROOT.parts) - 4])
                if source.is_file() and not {"evals", "__pycache__"} & set(name.parts[1:]):
                    self.assertTrue((home / name).is_file(), f"{name.as_posix()} was not installed")
            for source in (ROOT / "departments").glob("*/agents/*.md"):
                self.assertTrue((Path(target) / ".factory" / "agents" / source.name).is_file(), source.name)

    def test_claude(self):
        self.install("claude", ".claude/skills")

    def test_codex(self):
        self.install("codex", ".agents/skills")


if __name__ == "__main__":
    unittest.main()
