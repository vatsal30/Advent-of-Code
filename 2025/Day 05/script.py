import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def parse_ranges(data):
    return sorted([int(a), int(b)] for a, b in (r.split("-") for r in data))


@timed
def merge_ranges(ranges):
    merged = []
    for x, y in ranges:
        if merged and x <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], y)
        else:
            merged.append([x, y])
    return merged


@timed
def part_1(ranges, available):
    return sum(any(x <= i <= y for x, y in ranges) for i in map(int, available))


@timed
def part_2(ranges):
    return sum(y - x + 1 for x, y in ranges)


fresh, available = (lines(data) for data in blocks(read_input()))
ranges = merge_ranges(parse_ranges(fresh))
answer(1, part_1(ranges, available))
answer(2, part_2(ranges))
