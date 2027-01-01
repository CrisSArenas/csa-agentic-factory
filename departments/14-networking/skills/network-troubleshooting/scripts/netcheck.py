#!/usr/bin/env python3
# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
# Part of CSA Agentic Factory: https://github.com/CrisSArenas/csa-agentic-factory
"""Test one connection step by step, and name the first broken step.

    python netcheck.py https://api.example.com/health
    python netcheck.py db.internal:5432
    python netcheck.py mail.example.com:465 --tls

It makes one normal connection to each address of ONE host and port, and changes nothing.
Use it only for systems that you are allowed to use.

Exit codes: 0 all steps work, 1 a step is broken, 2 could not run, 3 only some addresses work.
"""
import argparse
import datetime as dt
import http.client
import json
import socket
import ssl
import sys
import time
from urllib.parse import urlsplit

HINTS = {
    "not found": "The name has no address. Check the spelling, the DNS server and the search ending.",
    "refused": "The host was reached, but nothing accepts on this port. Is the service running, and does it listen on more than 127.0.0.1?",
    "timeout": "No answer came back. A firewall drops it, the route is wrong, or the way back is broken.",
    "no route": "This machine knows no way to the address. Check routes, VPN and IPv6.",
    "expired": "The certificate has expired. Renew it, and load the service again. Check the clock of this machine too.",
    "wrong name": "The certificate is for another name. Use the right name, and not the address.",
    "not trusted": "The certificate is not trusted here. Is a part of the chain missing, or is a company proxy in between?",
    "no tls": "The other side does not speak TLS on this port, or closed the connection.",
    "tls timeout": "The port is open, but the encryption never finished. Large packets may be lost on the way, or a device in between holds the traffic. Test the packet size: references/commands.md",
    "no answer": "Connected, but no HTTP answer came. Look at the application, or at the packet size.",
    "server error": "You reached a server that reports an error. For 502, 503 and 504, look at the system behind the proxy.",
}


def parse(target, force_tls):
    """Return (host, port, tls, path or None)."""
    if "://" in target:
        parts = urlsplit(target)
        if parts.scheme not in ("http", "https"):
            raise ValueError("use http, https or HOST:PORT")
        tls = parts.scheme == "https"
        path = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
        host, port = parts.hostname, parts.port or (443 if tls else 80)
    else:
        parts = urlsplit(f"//{target}")
        host, port, tls, path = parts.hostname, parts.port, force_tls, None
        if port is None:
            raise ValueError("the port is missing. Write HOST:PORT")
    if not host:
        raise ValueError("the host is missing")
    return host, port, tls, path


def timed(action):
    start = time.perf_counter()
    result = action()
    return result, (time.perf_counter() - start) * 1000


def find_addresses(host, port, family):
    found = socket.getaddrinfo(host, port, family, socket.SOCK_STREAM)
    return list(dict.fromkeys((item[0], item[4]) for item in found))


def connect_problem(error):
    if isinstance(error, (socket.timeout, TimeoutError)):
        return "timeout"
    if isinstance(error, ConnectionRefusedError):
        return "refused"
    return "no route"


def tls_problem(error):
    if isinstance(error, ssl.SSLCertVerificationError):
        text = str(error).lower()
        if "expired" in text:
            return "expired"
        return "wrong name" if "match" in text or "mismatch" in text else "not trusted"
    return "tls timeout" if isinstance(error, TimeoutError) or "timed out" in str(error) else "no tls"


def check_address(family, address, host, tls, path, timeout, context):
    """Return the steps for one address as (ok, step, detail, milliseconds, problem)."""
    steps = []
    label = f"{address[0]} port {address[1]}"
    connection = socket.socket(family, socket.SOCK_STREAM)
    connection.settimeout(timeout)
    try:
        try:
            _, ms = timed(lambda: connection.connect(address))
            steps.append((True, "connect", label, ms, None))
        except OSError as error:
            problem = connect_problem(error)
            return [(False, "connect", f"{label}: {problem}", None, problem)]
        if tls:
            try:
                connection, ms = timed(lambda: context.wrap_socket(connection, server_hostname=host))
                ends = dt.datetime.fromtimestamp(ssl.cert_time_to_seconds(connection.getpeercert()["notAfter"]), dt.timezone.utc)
                days = (ends - dt.datetime.now(dt.timezone.utc)).days
                steps.append((True, "encryption", f"{connection.version()}, valid for {days} days", ms, None))
            except (OSError, ssl.SSLError) as error:
                problem = tls_problem(error)
                detail = getattr(error, "verify_message", "") or str(error)
                steps.append((False, "encryption", f"{problem}: {detail}"[:150], None, problem))
                return steps
        if path is not None:
            client = http.client.HTTPConnection(host, address[1], timeout=timeout)
            client.sock = connection
            try:
                def ask():
                    default = 443 if tls else 80
                    name = host if address[1] == default else f"{host}:{address[1]}"
                    client.putrequest("GET", path, skip_host=True)
                    client.putheader("Host", name)
                    client.putheader("User-Agent", "netcheck")
                    client.putheader("Connection", "close")
                    client.endheaders()
                    return client.getresponse().status
                status, ms = timed(ask)
                bad = status >= 500
                steps.append((not bad, "answer", str(status), ms, "server error" if bad else None))
            except (OSError, http.client.HTTPException) as error:
                steps.append((False, "answer", f"no answer: {error}"[:150], None, "no answer"))
        return steps
    finally:
        connection.close()


def check(target, force_tls=False, family=socket.AF_UNSPEC, timeout=5.0, context=None):
    """Return (list of steps, number of good addresses, number of addresses)."""
    host, port, tls, path = parse(target, force_tls)
    context = context or ssl.create_default_context()
    try:
        addresses, ms = timed(lambda: find_addresses(host, port, family))
    except OSError as error:  # socket.gaierror
        return [(False, "name", f"{host}: {getattr(error, 'strerror', None) or error}", None, "not found")], 0, 0
    steps = [(True, "name", ", ".join(a[1][0] for a in addresses), ms, None)]
    good = 0
    for kind, address in addresses:
        result = check_address(kind, address, host, tls, path, timeout, context)
        steps += result
        good += all(step[0] for step in result)
    return steps, good, len(addresses)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", help="URL, or HOST:PORT")
    parser.add_argument("--tls", action="store_true", help="use encryption with HOST:PORT")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-4", dest="family", action="store_const", const=socket.AF_INET, help="IPv4 only")
    group.add_argument("-6", dest="family", action="store_const", const=socket.AF_INET6, help="IPv6 only")
    parser.add_argument("--timeout", type=float, default=5.0, help="seconds for each step")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        steps, good, total = check(args.target, args.tls, args.family or socket.AF_UNSPEC, args.timeout)
    except ValueError as error:
        print(f"Could not run: {error}", file=sys.stderr)
        return 2
    broken = [step for step in steps if not step[0]]
    if args.json:
        keys = ("ok", "step", "detail", "ms", "problem")
        print(json.dumps({"target": args.target, "good_addresses": good, "addresses": total, "steps": [dict(zip(keys, s)) for s in steps]}, indent=2))
    else:
        for ok, step, detail, ms, _ in steps:
            print(f"{'ok' if ok else 'BROKEN':7}{step:12}{detail:42}{f'{ms:.0f} ms' if ms is not None else ''}".rstrip())
        print()
        if broken:
            if good:
                print(f"Only {good} of {total} addresses work. Users will see this as an error that comes and goes.")
            print(f"First broken step: {broken[0][1]}. {HINTS[broken[0][4]]}")
        else:
            print("No broken step found with a small request.\nIf larger data hangs, test the packet size: references/commands.md")
    return 0 if not broken else 3 if good else 1


if __name__ == "__main__":
    sys.exit(main())
