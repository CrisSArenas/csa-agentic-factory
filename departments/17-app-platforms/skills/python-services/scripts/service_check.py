#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Find the usual traps in Python services. It reads the code and never runs it.

    python3 service_check.py src/
    python3 service_check.py app.py --json

A line with "# ok:" and a reason is left out. This is a quick look, no replacement for ruff, types and tests.

Exit codes: 0 nothing found, 1 something found, 2 could not run, 3 some files could not be read.
"""
import argparse
import ast
import json
import sys
from pathlib import Path

SKIP = {".venv", "venv", "node_modules", ".git", "__pycache__", "build", "dist", ".tox", "site-packages"}
HTTP = {"get", "post", "put", "patch", "delete", "head", "options", "request"}
BLOCKING = {"time.sleep", "subprocess.run", "subprocess.call", "subprocess.check_output", "subprocess.check_call", "os.system", "urllib.request.urlopen", "socket.create_connection"}
DANGER = {"eval": "runs text as code", "exec": "runs text as code", "pickle.loads": "can run code of a stranger", "pickle.load": "can run code of a stranger",
          "marshal.loads": "can crash on foreign data", "os.system": "goes through a shell"}


def dotted(node):
    """Return 'a.b.c' for a name, or None."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else None


class Finder(ast.NodeVisitor):
    def __init__(self):
        self.found, self.functions, self.names = [], [], {}

    def say(self, level, node, text):
        self.found.append((level, node.lineno, text))

    def visit_Import(self, node):
        for alias in node.names:
            self.names[alias.asname or alias.name.split(".")[0]] = alias.name if alias.asname else alias.name.split(".")[0]

    def visit_ImportFrom(self, node):
        for alias in node.names:
            self.names[alias.asname or alias.name] = f"{node.module}.{alias.name}"

    def function(self, node, is_async):
        plain = [*node.args.posonlyargs, *node.args.args]
        for argument, default in zip(plain[len(plain) - len(node.args.defaults):], node.args.defaults):
            self.default(argument, default)
        for argument, default in zip(node.args.kwonlyargs, node.args.kw_defaults):
            self.default(argument, default)
        self.functions.append((node.name, is_async))
        self.generic_visit(node)
        self.functions.pop()

    def default(self, argument, value):
        if isinstance(value, (ast.List, ast.Dict, ast.Set)) or isinstance(value, ast.Call) and dotted(value.func) in ("list", "dict", "set"):
            self.say("MEDIUM", value, f"default value of '{argument.arg}' is shared by all calls")

    def visit_FunctionDef(self, node):
        self.function(node, False)

    def visit_AsyncFunctionDef(self, node):
        self.function(node, True)

    def visit_Lambda(self, node):
        self.functions.append(("lambda", False))
        self.generic_visit(node)
        self.functions.pop()

    def visit_ExceptHandler(self, node):
        wide = node.type is None or dotted(node.type) in ("Exception", "BaseException")
        if wide and all(isinstance(line, (ast.Pass, ast.Continue)) or isinstance(line, ast.Expr) and isinstance(line.value, ast.Constant) for line in node.body):
            self.say("MEDIUM", node, "every error is swallowed without a word")
        elif node.type is None:
            self.say("MEDIUM", node, "a bare except also catches the end of the program")
        self.generic_visit(node)

    def visit_Call(self, node):
        name = dotted(node.func)
        if name:
            first, _, rest = name.partition(".")
            name = self.names.get(first, first) + (f".{rest}" if rest else "")
            self.call(node, name, {k.arg: k.value for k in node.keywords})
        self.generic_visit(node)

    def call(self, node, name, options):
        inside = self.functions[-1] if self.functions else (None, False)
        http = name.startswith(("requests.", "httpx.")) and name.split(".")[-1] in HTTP and name.count(".") == 1
        if inside[1] and (http or name in BLOCKING):
            self.say("HIGH", node, f"{name} blocks the event loop in async def {inside[0]}")
        if http and name.startswith("requests.") and "timeout" not in options and None not in options:
            self.say("HIGH", node, f"{name} has no timeout")
        if name == "urllib.request.urlopen" and "timeout" not in options and len(node.args) < 3:
            self.say("HIGH", node, f"{name} has no timeout")
        if name in DANGER and not (name in ("eval", "exec") and node.args and isinstance(node.args[0], ast.Constant)):
            self.say("HIGH", node, f"{name} {DANGER[name]}")
        if name.startswith("subprocess.") and isinstance(options.get("shell"), ast.Constant) and options["shell"].value is True and node.args and not isinstance(node.args[0], ast.Constant):
            self.say("HIGH", node, f"{name} with shell=True and text that is put together")
        if name in ("yaml.load", "yaml.load_all") and "Safe" not in (dotted(options.get("Loader")) or (dotted(node.args[1]) if len(node.args) > 1 else None) or ""):
            self.say("HIGH", node, f"{name} without a safe loader can run code")
        if name.endswith("datetime.utcnow") or name.endswith("datetime.now") and not node.args and "tz" not in options:
            self.say("MEDIUM", node, f"{name.split('.', 1)[-1] if name.startswith('datetime.datetime') else name}() has no time zone")
        if name.startswith(("requests.", "httpx.")) and isinstance(options.get("verify"), ast.Constant) and options["verify"].value is False:
            self.say("HIGH", node, "verify=False accepts every certificate")


def check(text):
    """Return [(level, line, text)] for one file."""
    finder = Finder()
    finder.visit(ast.parse(text))
    lines = text.splitlines()
    found = dict.fromkeys(f for f in finder.found if "# ok:" not in lines[f[1] - 1])  # no doubles, same order every time
    return sorted(found, key=lambda f: f[1])


def files(paths):
    for path in map(Path, paths):
        if path.is_dir():
            yield from (p for p in sorted(path.rglob("*.py")) if not SKIP & set(p.parts))
        else:
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    missing = [p for p in args.paths if not Path(p).exists()]
    if missing:
        print(f"Could not run: {missing[0]} does not exist", file=sys.stderr)
        return 2
    found, unread, count = [], [], 0
    for path in files(args.paths):
        try:
            found += [{"level": level, "file": path.as_posix(), "line": line, "text": text} for level, line, text in check(path.read_text(encoding="utf-8"))]
            count += 1
        except (OSError, SyntaxError, ValueError, RecursionError) as error:
            unread.append(f"{path.as_posix()}: {error}")
    if args.json:
        print(json.dumps({"found": found, "not_read": unread, "files": count}, indent=2))
    else:
        for f in sorted(found, key=lambda f: (f["level"] != "HIGH", f["file"], f["line"])):
            print(f"{f['level']:8}{f['file'] + ':' + str(f['line']):32} {f['text']}")
        for line in unread:
            print(f"not read  {line}")
        print(f"\n{count} files, {len(found)} found, {len(unread)} not read")
    return 1 if found else 3 if unread else 0


if __name__ == "__main__":
    sys.exit(main())
