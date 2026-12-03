import re
import sys
from pathlib import Path


def read_input(name=None):
    """Read inputs.txt next to the script. `python script.py sample` reads sample.txt."""
    name = name or (sys.argv[1] if len(sys.argv) > 1 else "inputs")
    path = Path(name)
    if not path.suffix:
        path = path.with_suffix(".txt")
    if not path.is_absolute():
        path = Path(sys.argv[0]).resolve().parent / path
    return path.read_text().rstrip("\n")


def lines(text):
    return text.splitlines()


def blocks(text):
    return text.split("\n\n")


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


def grid(text, cast=str):
    return [[cast(c) for c in row] for row in text.splitlines()]


def grid_dict(text, cast=str):
    return {(r, c): cast(ch) for r, row in enumerate(text.splitlines()) for c, ch in enumerate(row)}


def find_all(g, target):
    if isinstance(g, dict):
        return [p for p, v in g.items() if v == target]
    return [(r, c) for r, row in enumerate(g) for c, v in enumerate(row) if v == target]


def find(g, target):
    found = find_all(g, target)
    return found[0] if found else None
