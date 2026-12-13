import sys
from math import isqrt
from pathlib import Path
import re

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def process_input(data):
    m = re.search(r"Seed: ([a-z]+)", data[0])
    seed = m.group(1)
    m = re.search(r"Password start: (\d+)", data[1])
    start = int(m.group(1)) - 1
    m = re.search(r"Password length: (\d+)", data[2])
    length = int(m.group(1))

    return seed, start, length


@timed
def part_1(seed, start, length):
    required = start + length
    i = 0
    while len(seed) < required:
        seed = seed + seed[i : 2 * i + 1][::-1]
        i += 1
    return seed[start : start + length]


def char_at(seed, p):
    # Never dropping the front, step i appends S[2i], S[2i-1], ..., S[i],
    # starting at position len(seed) + i(i+1)/2. Follow p back to the seed.
    while p >= len(seed):
        offset = p - len(seed)
        i = (isqrt(8 * offset + 1) - 1) // 2
        p = 2 * i - (offset - i * (i + 1) // 2)
    return seed[p]


@timed
def part_2(seed, start, length):
    start += 100000000000000
    return "".join(char_at(seed, p) for p in range(start, start + length))


seed, start, length = process_input(lines(read_input()))
answer(1, part_1(seed, start, length))
answer(2, part_2(seed, start, length))
