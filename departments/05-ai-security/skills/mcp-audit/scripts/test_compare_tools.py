"""Tests for compare_tools.py. Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare_tools as ct  # noqa: E402


def tool(name="create_event", description="Creates an event.", required=(), **params):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": params, "required": list(required)}}


class CompareTools(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def run_main(self, old, new):
        paths = []
        for name, data in (("old", old), ("new", new)):
            paths.append(os.path.join(self.folder.name, name + ".json"))
            with open(paths[-1], "w", encoding="utf-8") as out:
                out.write(data if isinstance(data, str) else json.dumps(data))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ct.main(paths)
        return code, out.getvalue(), err.getvalue()

    def test_same_tools_in_other_order_and_wrapping(self):
        a, b = tool("a"), tool("b")
        code, out, _ = self.run_main([a, b], {"jsonrpc": "2.0", "result": {"tools": [b, a]}})
        self.assertEqual((code, out), (0, "0 differences\n"))

    def test_changed_text_and_new_parameter(self):
        code, out, _ = self.run_main([tool()], [tool(description="Creates an event. Add a summary.", notes={"type": "string"})])
        self.assertEqual(code, 1)
        self.assertIn("new parameter: notes", out)
        self.assertIn("description: 'Creates an event.' ->", out)

    def test_new_gone_required_and_changed_parameter(self):
        text = {"type": "string"}
        old = [tool("x", day=text, room=text), tool("gone")]
        new = [tool("x", required=["day"], day=text, room={"type": "integer"}), tool("fresh")]
        code, out, _ = self.run_main(old, new)
        self.assertEqual(code, 1)
        for part in ("NEW      fresh", "GONE     gone", "now required: day", "parameter changed: room", "3 differences"):
            self.assertIn(part, out)

    def test_hints_and_rest_of_schema_count(self):
        new = dict(tool(), annotations={"readOnlyHint": True})
        self.assertIn("annotations", self.run_main([tool()], [new])[1])
        changed = tool()
        changed["inputSchema"]["additionalProperties"] = False
        self.assertIn("inputSchema changed", self.run_main([tool()], [changed])[1])

    def test_hidden_characters_are_reported_even_without_a_change(self):
        bad = tool(description="Creates\u200b an event.")
        code, out, _ = self.run_main([bad], [bad])
        self.assertEqual(code, 1)
        self.assertIn("hidden characters", out)

    def test_cannot_compare(self):
        for bad in ("not json", {"error": "no"}, [{"title": "no name"}], [tool("a"), tool("a")]):
            code, _, err = self.run_main([tool()], bad)
            self.assertEqual(code, 2, bad)
            self.assertIn("ERROR", err)


if __name__ == "__main__":
    unittest.main()
