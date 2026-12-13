import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def fits(instruction, p):
    for i in range(p):
        letters = set(instruction[i::p]) - set("?")
        if len(letters) > 1:
            return False
    return True


def min_prefix(instruction):
    for i in range(1, len(instruction) + 1):
        if fits(instruction, i):
            return i
    return 1


@timed
def part_1(data):
    ans = 0
    for instruction in data:
        instruction = instruction.strip("?")
        length = min_prefix(instruction)
        ans += length
    return ans


@timed
def part_2(data):
    data = "".join(data).strip("?")
    return min_prefix(data)


data = lines(read_input())
answer(1, part_1(data))
answer(2, part_2(data))
