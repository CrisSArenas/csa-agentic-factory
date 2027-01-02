#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Look at the security headers of one of your own pages. It reads a saved answer and sends nothing.

    curl -sI https://YOUR-APP/ > headers.txt
    python headers_check.py headers.txt
    curl -sI https://YOUR-APP/ | python headers_check.py -

After redirects, only the last answer counts. Good headers do not make an application safe.
They are one layer of several.

Exit codes: 0 nothing found, 1 something is missing or weak, 2 could not run.
"""
import argparse
import re
import sys


def last_answer(text):
    """Return {name: [values]} of the last answer in the output of curl -I."""
    blocks = [b for b in re.split(r"\r?\n\r?\n", text.strip()) if re.match(r"HTTP/", b.strip())]
    if not blocks:
        raise ValueError("no answer found. Save it with: curl -sI https://YOUR-APP/ > headers.txt")
    headers = {}
    for line in blocks[-1].strip().splitlines()[1:]:
        name, sign, value = line.partition(":")
        if sign:
            headers.setdefault(name.strip().lower(), []).append(value.strip())
    return headers


def policy_of(value):
    """Cut a content security policy into {directive: [sources]}."""
    return {words[0].lower(): [w.lower() for w in words[1:]] for words in (part.split() for part in value.split(";")) if words}


def check_policy(value):
    policy, found = policy_of(value), []
    scripts = policy.get("script-src", policy.get("default-src"))
    if scripts is None:
        return [("WEAK", "content-security-policy", "says nothing about scripts. Add script-src or default-src")]
    strict = any(s.startswith(("'nonce-", "'sha256-", "'sha384-", "'sha512-")) for s in scripts)
    for source in scripts:
        if source == "'unsafe-inline'" and not strict:
            found.append(("WEAK", "content-security-policy", "'unsafe-inline' for scripts switches most of the protection off"))
        elif source in ("*", "http:", "https:", "data:") and "'strict-dynamic'" not in scripts:
            found.append(("WEAK", "content-security-policy", f"{source} allows scripts from nearly everywhere"))
        elif source == "'unsafe-eval'":
            found.append(("WEAK", "content-security-policy", "'unsafe-eval' lets text become code"))
    if "base-uri" not in policy:
        found.append(("WEAK", "content-security-policy", "base-uri is missing. Set it to 'none'"))
    return found


def check(headers):
    """Return a list of (level, header, text)."""
    def first(name):
        return (headers.get(name) or [""])[0]

    found, policy = [], first("content-security-policy")
    hsts = re.search(r"max-age\s*=\s*\"?(\d+)", first("strict-transport-security"), re.IGNORECASE)
    if not hsts:
        found.append(("MISSING", "strict-transport-security", "browsers may use the unprotected way"))
    elif int(hsts.group(1)) < 15_552_000:
        found.append(("WEAK", "strict-transport-security", f"max-age is {int(hsts.group(1)) // 86400} days. Raise it to at least 180 when everything works"))
    if policy:
        found += check_policy(policy)
    elif first("content-security-policy-report-only"):
        found.append(("WEAK", "content-security-policy", "only reports. Switch it on when the reports are quiet"))
    else:
        found.append(("MISSING", "content-security-policy", "a foreign script in the page could do everything"))
    if first("x-content-type-options").lower() != "nosniff":
        found.append(("MISSING", "x-content-type-options", "set it to nosniff"))
    if "frame-ancestors" not in policy_of(policy) and first("x-frame-options").upper() not in ("DENY", "SAMEORIGIN"):
        found.append(("MISSING", "frame-ancestors", "other pages can show yours in a frame"))
    if not first("referrer-policy"):
        found.append(("MISSING", "referrer-policy", "set it to strict-origin-when-cross-origin"))
    if first("access-control-allow-origin") == "*" and first("access-control-allow-credentials").lower() == "true":
        found.append(("WEAK", "access-control-allow-origin", "* together with credentials. Name the allowed pages"))
    for name in ("x-powered-by", "x-aspnet-version"):
        if first(name):
            found.append(("WEAK", name, "tells strangers what you run. Remove it"))
    for cookie in headers.get("set-cookie", []):
        name, rest = cookie.split("=", 1)[0], cookie.lower()
        missing = [word for word in ("secure", "httponly", "samesite") if not re.search(rf";\s*{word}\b", rest)]
        if missing:
            found.append(("WEAK", f"cookie {name}", f"without {', '.join(missing)}"))
    return sorted(found, key=lambda f: (f[0], f[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="output of curl -sI, or - for standard input")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8", errors="replace").read()
        found = check(last_answer(text))
    except (OSError, ValueError) as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    for level, name, text in found:
        print(f"{level:<9}{name:<30} {text}")
    print(f"{len(found)} points" if found else "Nothing found in the headers. They are only one layer")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
