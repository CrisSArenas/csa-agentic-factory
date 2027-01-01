#!/usr/bin/env python3
"""Contrast of two colors after the WCAG 2.2 formula.

Part of CSA Agentic Factory by Cristian Arenas. Copyright 2026. Apache-2.0.
https://github.com/CrisSArenas/csa-agentic-factory

    python contrast.py "#767676" "#ffffff"

Exit code 0: enough for normal text (4.5 to 1). Exit code 1: not enough.
"""
import re
import sys


def parse(color):
    """'#abc' or '#aabbcc' becomes three numbers from 0 to 255."""
    text = color.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", text):
        text = "".join(c * 2 for c in text)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", text):
        raise ValueError(f"not a color like #1a2b3c: {color}")
    return tuple(int(text[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    parts = []
    for value in rgb:
        c = value / 255
        parts.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(first, second):
    a, b = luminance(parse(first)), luminance(parse(second))
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        ratio = contrast(*argv)
    except ValueError as error:
        print(f"ERROR  {error}", file=sys.stderr)
        return 2
    # Cut off, never round up: 4.499 is not 4.5
    print(f"contrast {int(ratio * 100) / 100:.2f} to 1")
    for name, limit in (("normal text (AA)", 4.5), ("large text, icons, borders (AA)", 3.0), ("normal text (AAA)", 7.0)):
        print(f"{'ok ' if ratio >= limit else 'NO '} {name}: {limit} to 1")
    return 0 if ratio >= 4.5 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
