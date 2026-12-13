import re
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *

PATTERNS = {
    "absolute": re.compile(r"^(?P<name>[A-Z]+) is at (?P<x>[+-]?\d+),(?P<y>[+-]?\d+)$"),
    "relative": re.compile(
        r"^(?P<name>[A-Z]+) is (?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<ref>[A-Z]+)$"
    ),
    "between": re.compile(
        r"^(?P<name>[A-Z]+) is between (?P<a>[A-Z]+) and (?P<b>[A-Z]+)$"
    ),
}


def parse_line(line):
    line = line.strip()
    for kind, pat in PATTERNS.items():
        m = pat.match(line)
        if m:
            d = m.groupdict()
            for k in ("x", "y", "dx", "dy"):
                if k in d:
                    d[k] = int(d[k])
            return kind, d


def process_input(data):
    clues = defaultdict(list)
    for line in data:
        kind, d = parse_line(line)
        clues[d["name"]].append((kind, d))
    return clues


def find_coord(name, clues, coords):
    if name in coords:
        return coords[name]

    coords[name] = None
    for kind, d in clues.get(name, []):
        if kind == "absolute":
            coords[name] = (d["x"], d["y"])
        elif kind == "relative":
            ref = find_coord(d["ref"], clues, coords)
            if ref:
                coords[name] = (ref[0] + d["dx"], ref[1] + d["dy"])
        else:
            a = find_coord(d["a"], clues, coords)
            b = find_coord(d["b"], clues, coords)
            if a and b:
                coords[name] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
        if coords[name]:
            break
    return coords[name]


def part_1(clues):
    return find_coord("SHOVEL", clues, {})


def to_equation(kind, d):
    if kind == "absolute":
        return {d["name"]: 1, "x": -d["x"], "y": -d["y"]}
    if kind == "relative":
        return {d["name"]: 1, d["ref"]: -1, "x": -d["dx"], "y": -d["dy"]}
    return {d["name"]: 2, d["a"]: -1, d["b"]: -1}


def substitute(eq, name, rule):
    """Replace name in eq with its rule, dropping anything that cancels to 0."""
    if name not in eq:
        return eq
    new = dict(eq)
    m = new.pop(name)
    for other, c in rule.items():
        new[other] = new.get(other, 0) + m * c
    return {k: c for k, c in new.items() if c != 0}


def unknowns(eq):
    return [k for k in eq if k not in ("x", "y")]


def solve(clues):
    rules = {}
    for name_clues in clues.values():
        for kind, d in name_clues:
            eq = to_equation(kind, d)
            for name in unknowns(eq):
                if name in rules:
                    eq = substitute(eq, name, rules[name])

            if not unknowns(eq):
                continue  # redundant clue

            # rearrange to: new = everything else
            new = unknowns(eq)[0]
            m = eq.pop(new)
            rule = {k: Fraction(-c) / m for k, c in eq.items()}

            for old in rules:
                rules[old] = substitute(rules[old], new, rule)
            rules[new] = rule
    return rules


def part_2(clues):
    rule = solve(clues).get("X")
    if rule is None or unknowns(rule):
        return None
    return int(rule.get("x", 0)), int(rule.get("y", 0))


clues = process_input(lines(read_input()))
answer(1, part_1(clues))
answer(2, part_2(clues))
