import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


@timed
def part_1(data):
    ans = 0
    start = 50
    for seq in data:
        if seq[0] == "R":
            start = (start + int(seq[1:])) % 100
        else:
            start = (start - int(seq[1:])) % 100
        if start == 0:
            ans += 1
    return ans


@timed
def part_2(data):
    ans = 0
    start = 50
    for seq in data:
        n = int(seq[1:])
        if seq[0] == "R":
            ans += (start + n) // 100
            start = (start + n) % 100
        else:
            ans += n // 100
            if start != 0 and n % 100 >= start:
                ans += 1
            start = (start - n) % 100
    return ans


data = lines(read_input())
answer(1, part_1(data))
answer(2, part_2(data))
