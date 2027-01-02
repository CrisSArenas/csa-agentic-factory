#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Divide code into units for a security audit, and measure what was really reviewed.

    python audit.py plan                          list the code and make units
    python audit.py status                        what is reviewed, open or changed
    python audit.py show U-03                     files of one unit
    python audit.py read U-03 --by hunter-1       record that all its files were read
    python audit.py read U-03 --by hunter-1 --only src/a.py
    python audit.py report                        check the findings and the coverage

It reads your code and writes only into the folder .audit
Exit codes: 0 complete, 1 a confirmed high or critical finding, 2 could not run, 3 incomplete.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

CODE = set(""".py .pyw .js .jsx .mjs .cjs .ts .tsx .vue .svelte .java .kt .kts .scala .groovy .go .rs .rb .php .cs .vb .fs
.c .h .cc .cpp .hpp .m .mm .swift .dart .ex .exs .erl .lua .pl .pm .r .sol .sh .bash .ps1 .psm1 .bat .cmd .sql
.html .htm .jsp .jspx .aspx .ascx .cshtml .razor .vbhtml .astro .mts .cts .ipynb .graphql .gql .proto .groovy .clj .bicep .hcl .rego .ejs .erb .jinja .j2 .twig .tf .yml .yaml .toml .ini .conf .cfg .xml .gradle .properties""".split())
CODE_NAMES = {"Dockerfile", "Makefile", "Jenkinsfile", "Caddyfile", "nginx.conf", ".htaccess"}
OTHERS = re.compile(r"(^|/)(node_modules|vendor|third_party|dist|build|out|target|\.venv|venv|__pycache__|\.git|\.audit|\.factory)/|\.min\.(js|css)$|(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|poetry\.lock|uv\.lock)$|\.(pb|generated|g)\.\w+$|_pb2\.py$")
TESTS = re.compile(r"(^|/)(tests?|specs?|__tests__|fixtures|testdata)/|(^|/)test_[^/]+$|[._-](test|spec)\.\w+$", re.I)
MAX_BYTES = 400_000
SIGNS = {  # sign: (weight, pattern). They only order the work. They are not findings.
    "entrance": (3, r"@(app|router|api|blueprint|bp)\.\w+\(|\b(app|router)\.(get|post|put|patch|delete|all)\(|@(Get|Post|Put|Patch|Delete|Request)Mapping|\[Http(Get|Post|Put|Patch|Delete)|http\.HandleFunc|def (get|post|put|patch|delete)\(self|\$_(GET|POST|REQUEST|COOKIE)"),
    "access": (3, r"(?i)\b(login|logout|authenticat|authoriz|permission|is_admin|role|session|jwt|oauth|password|csrf)"),
    "query": (2, r"(?i)\b(execute|executemany|raw|query|createQuery)\s*\(|\b(select|insert into|update|delete from)\b.{0,80}(\+|%s|\$\{|\{)"),
    "command": (4, r"\b(subprocess|os\.system|os\.popen|child_process|Runtime\.getRuntime|ProcessBuilder|exec\.Command|shell_exec|eval|exec|Invoke-Expression)\b"),
    "file": (2, r"\b(open|readFile\w*|writeFile\w*|sendFile|send_file|unlink|extractall|move_uploaded_file|FileInputStream|os\.Open)\s*\("),
    "network": (2, r"\b(requests\.\w+|urlopen|fetch|axios|http\.Get|HttpClient|curl_exec|WebClient)\b"),
    "parser": (3, r"\b(pickle|marshal|yaml\.load|unserialize|ObjectInputStream|BinaryFormatter|XMLParser|DocumentBuilder|innerHTML|dangerouslySetInnerHTML|render_template_string)\b"),
    "secret": (2, r"(?i)\b(secret|api_?key|private_?key|access_?token|encrypt|decrypt|md5|sha1|random)\b"),
    "money": (2, r"(?i)\b(payment|refund|balance|invoice|price|coupon|transfer|withdraw)\w*"),
}
STATUSES, SEVERITIES = ("confirmed", "needs proof", "rejected"), ("critical", "high", "medium", "low")
NEEDED = ("attacker", "path", "missing", "proof", "against", "fix", "found_by", "checked_by")


class Stop(Exception):
    pass


def fingerprint(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def all_files(root):
    """Files known to git and new ones, without ignored ones. Without git: every file."""
    done = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"], capture_output=True)
    if done.returncode == 0:
        names = [n for n in done.stdout.decode("utf-8", "replace").split("\0") if n]
    else:
        names = [(Path(folder) / f).relative_to(root).as_posix() for folder, _, files in os.walk(root) for f in files]
    return sorted({n for n in names if (root / n).is_file() and not (root / n).is_symlink()})


def sort_files(root, with_tests=False):
    """Return (code files, {reason: files that are left out})."""
    code, left = [], {"from others or generated": [], "tests": [], "too large": [], "not code": []}
    for name in all_files(root):
        path = root / name
        if OTHERS.search(name):
            left["from others or generated"].append(name)
        elif path.suffix.lower() not in CODE and path.name not in CODE_NAMES:
            left["not code"].append(name)
        elif TESTS.search(name) and not with_tests:
            left["tests"].append(name)
        elif path.stat().st_size > MAX_BYTES:
            left["too large"].append(name)
        else:
            code.append(name)
    return code, left


def signs_in(text):
    return {sign for sign, (_, pattern) in SIGNS.items() if re.search(pattern, text)}


def make_units(root, names, most_files, most_bytes):
    """Neighbors stay together. A folder is split when it is too much for one reviewer."""
    units, current, size, folder = [], [], 0, None
    for name in sorted(names, key=lambda n: (Path(n).parent.as_posix(), n)):
        here, weight = Path(name).parent.as_posix(), (root / name).stat().st_size
        small = len(current) < 3 and folder and here.startswith(folder.split("/")[0])
        if current and ((here != folder and not small) or len(current) >= most_files or size + weight > most_bytes):
            units.append(current)
            current, size = [], 0
        current.append(name)
        size, folder = size + weight, here
    if current:
        units.append(current)
    described = []
    for files in units:
        found = Counter(s for n in files for s in signs_in((root / n).read_text(encoding="utf-8", errors="replace")))
        score = sum(SIGNS[s][0] * min(count, 3) for s, count in found.items())
        described.append({"files": files, "signs": sorted(found), "score": score, "risk": "high" if score >= 12 else "medium" if score >= 5 else "low"})
    described.sort(key=lambda u: (-u["score"], u["files"][0]))
    return [{"id": f"U-{number:02d}", **unit} for number, unit in enumerate(described, 1)]


class Audit:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.home = self.root / ".audit"
        self.file = self.home / "audit.json"

    def load(self):
        if not self.file.exists():
            raise Stop("there is no plan yet. Run: audit.py plan")
        return json.loads(self.file.read_text(encoding="utf-8"))

    def save(self, data):
        self.home.mkdir(exist_ok=True)
        ignore = self.home / ".gitignore"
        if not ignore.exists():  # findings may describe open holes, so they stay out of git
            ignore.write_text("*\n", encoding="utf-8")
        temp = self.file.with_suffix(".tmp")
        temp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        os.replace(temp, self.file)

    def plan(self, most_files, most_kb, with_tests):
        code, left = sort_files(self.root, with_tests)
        if not code:
            raise Stop(f"no code files found in {self.root}")
        old = json.loads(self.file.read_text(encoding="utf-8")) if self.file.exists() else {}
        data = {"units": make_units(self.root, code, most_files, most_kb * 1000), "left_out": left, "reviews": old.get("reviews", {})}
        self.save(data)
        return data

    def unit_state(self, data, unit):
        """Return (status, files that are still open)."""
        open_files, changed = [], 0
        for name in unit["files"]:
            review, path = data["reviews"].get(name), self.root / name
            if not path.exists():
                continue
            if not review:
                open_files.append(name)
            elif review["hash"] != fingerprint(path):
                open_files.append(name)
                changed += 1
        if not open_files:
            return "reviewed", []
        if changed:
            return "changed since the review", open_files
        return ("partly reviewed" if len(open_files) < len(unit["files"]) else "not reviewed"), open_files

    def unplanned(self, data):
        known = {n for u in data["units"] for n in u["files"]} | {n for names in data["left_out"].values() for n in names}
        return [n for n in sort_files(self.root)[0] if n not in known]

    def read(self, unit_id, who, only):
        data = self.load()
        unit = next((u for u in data["units"] if u["id"].lower() == unit_id.lower()), None)
        if unit_id.lower() == "large":
            unit = {"id": "large", "files": data["left_out"]["too large"]}
        if not unit:
            raise Stop(f"no unit called {unit_id}")
        names = [Path(n).as_posix() for n in only] if only else unit["files"]
        wrong = [n for n in names if n not in unit["files"]]
        if wrong:
            raise Stop(f"not in {unit['id']}: {', '.join(wrong)}")
        for name in names:
            if (self.root / name).exists():
                data["reviews"][name] = {"by": who, "hash": fingerprint(self.root / name)}
        self.save(data)
        return self.unit_state(data, unit)

    def findings(self):
        """Return (findings, problems in their format)."""
        path = self.home / "findings.json"
        if not path.exists():
            return [], []
        try:
            items = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            raise Stop(f"findings.json is not valid JSON: {error}")
        if not isinstance(items, list):
            raise Stop("findings.json must be a list")
        problems, seen = [], set()
        for number, item in enumerate(items, 1):
            label = item.get("id") or f"finding {number}"

            def bad(text):
                problems.append(f"{label}: {text}")

            if label in seen:
                bad("the id is used twice")
            seen.add(label)
            status = item.get("status")
            if status not in STATUSES:
                bad(f"status must be one of: {', '.join(STATUSES)}")
            if not item.get("title"):
                bad("title is missing")
            if status == "confirmed":
                for part in NEEDED:
                    if not str(item.get(part) or "").strip():
                        bad(f"{part} is missing")
                if item.get("severity") not in SEVERITIES:
                    bad(f"severity must be one of: {', '.join(SEVERITIES)}")
                if item.get("checked_by") and item.get("checked_by") == item.get("found_by"):
                    bad("found_by and checked_by are the same. Somebody else must check it")
            elif item.get("severity"):
                bad("only confirmed findings have a severity")
            if status == "needs proof" and not item.get("unknown"):
                bad("unknown is missing: what is needed to decide?")
            if status == "rejected" and not item.get("reason"):
                bad("reason is missing: what stops it?")
            self.check_place(item, bad)
        return items, problems

    def check_place(self, item, bad):
        name, line = item.get("file"), item.get("line")
        if not name:
            return bad("file is missing")
        path = (self.root / name).resolve()
        if self.root not in path.parents or not path.is_file():
            return bad(f"{name} does not exist in this project")
        total = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
        if not isinstance(line, int) or not 1 <= line <= max(total, 1):
            bad(f"line {line} does not exist in {name} ({total} lines)")


def show_status(audit, data):
    print(f"{'UNIT':6}{'RISK':8}{'FILES':7}{'STATUS':26}SIGNS")
    counts = Counter()
    for unit in data["units"]:
        state, open_files = audit.unit_state(data, unit)
        counts[state] += 1
        text = state if state in ("reviewed", "not reviewed") else f"{state} ({len(open_files)} open)"
        print(f"{unit['id']:6}{unit['risk']:8}{len(unit['files']):<7}{text:26}{', '.join(unit['signs']) or '-'}  [{Path(unit['files'][0]).parent.as_posix()}]")
    left = {reason: names for reason, names in data["left_out"].items() if names}
    print("\nLEFT OUT: " + (", ".join(f"{len(names)} {reason}" for reason, names in left.items()) or "nothing"))
    for name in data["left_out"]["too large"]:
        print(f"  too large, look at it by hand: {name}")
    if data["left_out"]["too large"]:
        print("  then: audit.py read large --by NAME --only FILE")
    new = audit.unplanned(data)
    if new:
        print(f"NEW since the plan: {len(new)} files. Run: audit.py plan")
    return counts, new


def report(audit, data):
    counts, new = show_status(audit, data)
    items, problems = audit.findings()
    states = Counter(i.get("status") for i in items)
    serious = [i for i in items if i.get("status") == "confirmed" and i.get("severity") in ("critical", "high")]
    print(f"\nUnits: {', '.join(f'{n} {s}' for s, n in counts.items())}")
    print(f"Findings: {', '.join(f'{states[s]} {s}' for s in STATUSES)}")
    for item in serious:
        print(f"  {item['severity'].upper()}  {item.get('id')}  {item.get('title')}  ({item.get('file')}:{item.get('line')})")
    for problem in problems:
        print(f"PROBLEM  {problem}")
    unfinished = sum(n for s, n in counts.items() if s != "reviewed")
    large = data["left_out"]["too large"]
    large = [n for n in large if (audit.root / n).exists() and data["reviews"].get(n, {}).get("hash") != fingerprint(audit.root / n)]
    if unfinished or new or problems or large:
        print(f"INCOMPLETE: {unfinished} units open, {len(new)} new files, {len(large)} large files not looked at, {len(problems)} problems in the findings")
    if serious:
        return 1
    return 3 if unfinished or new or problems or large else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="folder of the project")
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("plan")
    p.add_argument("--files", type=int, default=12, help="most files in one unit")
    p.add_argument("--kb", type=int, default=100, help="most kilobytes in one unit")
    p.add_argument("--with-tests", action="store_true")
    commands.add_parser("status")
    p = commands.add_parser("show")
    p.add_argument("unit")
    p = commands.add_parser("read")
    p.add_argument("unit")
    p.add_argument("--by", required=True)
    p.add_argument("--only", nargs="+", default=[], metavar="FILE")
    commands.add_parser("report")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    audit = Audit(args.root)
    try:
        if args.command == "plan":
            data = audit.plan(args.files, args.kb, args.with_tests)
            files = sum(len(u["files"]) for u in data["units"])
            print(f"{files} code files in {len(data['units'])} units. {sum(map(len, data['left_out'].values()))} files left out (see `status`)")
            return 0
        data = audit.load()
        if args.command == "status":
            show_status(audit, data)
            return 0
        if args.command == "show":
            unit = next((u for u in data["units"] if u["id"].lower() == args.unit.lower()), None)
            if not unit:
                raise Stop(f"no unit called {args.unit}")
            open_files = audit.unit_state(data, unit)[1]
            for name in unit["files"]:
                print(f"{'open' if name in open_files else 'read':6}{name}")
            return 0
        if args.command == "read":
            state, open_files = audit.read(args.unit, args.by, args.only)
            print(f"{args.unit}: {state}" + (f", still open: {', '.join(open_files)}" if open_files else ""))
            return 0
        return report(audit, data)
    except Stop as stop:
        print(f"Could not run: {stop}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
