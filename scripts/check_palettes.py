#!/usr/bin/env python3
"""Check every published pair, required contrast and the live gallery. Python 3.9+."""

import argparse
from html.parser import HTMLParser
from itertools import combinations
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ROLES = "primary secondary accent background surface text muted-text border success warning error".split()
SHORT = "P S A BG SF T M B OK W E".split()
BASES = {"background", "surface"}
BLOCK = re.compile(r'^:root\[data-palette="([a-z0-9-]+)"\] \{([^{}]*)\}', re.M)
DECL = re.compile(r"^\s*--([a-z-]+):\s*(#[0-9a-fA-F]{6})\s*;\s*$", re.M)


def luminance(value):
    def linear(channel):
        s = int(channel, 16) / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    red, green, blue = (linear(value[i:i + 2]) for i in (1, 3, 5))
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first, second):
    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


def grade(value):
    return "T" if value >= 4.5 else "U" if value >= 3 else "×"


def matrix(colours):
    """Lower triangle. Never round before deciding a grade."""
    yield "| Pair | " + " | ".join(SHORT[:-1]) + " |"
    yield "| --- |" + " ---: |" * (len(ROLES) - 1)
    for i, role in enumerate(ROLES[1:], 1):
        cells = []
        for other in ROLES[:i]:
            ratio = contrast(colours[role], colours[other])
            cells.append(f"{ratio:.2f} {grade(ratio)}")
        cells.extend([""] * (len(ROLES) - 1 - i))
        yield f"| {SHORT[i]} | " + " | ".join(cells) + " |"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_palettes(source, label):
    result = {}
    for key, body in BLOCK.findall(source):
        require(key not in result, f"{label} duplicates {key}")
        entries = DECL.findall(body)
        require(sorted(a for a, _ in entries) == sorted(ROLES),
                f"{label} {key} needs one hex declaration for each role")
        result[key] = dict(entries)
    require(len(result) == 24, f"{label} contains {len(result)} of 24 palettes")
    return result


class Gallery(HTMLParser):
    def __init__(self):
        super().__init__()
        self.options = []

    def handle_starttag(self, tag, attrs):
        if tag == "option":
            self.options.append(dict(attrs).get("value"))


def check(show=None):
    source = (ROOT / "docs/colour-palettes.md").read_text(encoding="utf-8")
    css = (ROOT / "components/tokens.css").read_text(encoding="utf-8")
    palettes = read_palettes(source, "Guide")
    require(read_palettes(css, "CSS") == palettes, "Guide and token stylesheet differ")
    gallery = Gallery()
    gallery.feed((ROOT / "components/index.html").read_text(encoding="utf-8"))
    require(gallery.options == list(palettes), "Check gallery option values and order")
    require(show is None or show in palettes, f"Unknown palette {show}")
    sections = BLOCK.split(source)
    if show:
        print(show)
        print(*matrix(palettes[show]), sep="\n")
    default = re.search(r"^:root \{([^{}]+)\}", css, re.M)
    require(default and dict(DECL.findall(default.group(1))) == palettes.get("drafting-ink"),
            "Default CSS colours must match Drafting Ink")
    pairs = required = 0
    for i in range(1, len(sections), 3):
        key, tail = sections[i], sections[i + 2]
        colours = palettes[key]
        for a, b in combinations(ROLES, 2):
            value = contrast(colours[a], colours[b])
            pairs += 1
            if (a in BASES) != (b in BASES):
                minimum = 3 if "border" in (a, b) else 4.5
                require(value >= minimum, f"{key} {a}/{b} = {value:.4f}, needs {minimum}:1")
                required += 1
        require("\n".join(matrix(colours)) in tail, f"Stale contrast matrix for {key}")
        summary = (
            ("Text on canvas", "text", "background"),
            ("Muted on canvas", "muted-text", "background"),
            ("Button label on primary", "surface", "primary"),
            ("Border on canvas", "border", "background"),
        )
        for label, a, b in summary:
            ratio = contrast(colours[a], colours[b])
            require(f"{label} {ratio:.2f}:1" in sections[i - 1], f"Stale {label} for {key}")
    print(f"PASS · {len(palettes)} palettes · {pairs} pairs · {required} required pairings")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", metavar="ID", help="print one matrix, e.g. drafting-ink")
    args = parser.parse_args()
    try:
        check(args.show)
    except (OSError, ValueError) as error:
        print(f"FAIL · {error}", file=sys.stderr)
        sys.exit(1)
