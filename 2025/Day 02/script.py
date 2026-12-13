import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


@timed
def part_1(data):
    ans = 0
    for span in data:
        start, end = map(int, span.split("-"))
        i = 1
        while True:
            number = i * (10 ** len(str(i)) + 1)
            if start <= number <= end:
                ans += number
            elif number > end:
                break
            i += 1
    return ans


@timed
def part_2(data):
    ans = 0
    for span in data:
        start, end = map(int, span.split("-"))
        i = 1
        seen = set()
        while True:
            j = 2
            if len(str(i)) > len(str(end)) // 2:
                break
            while True:
                number = int(str(i) * j)
                if number not in seen and start <= number <= end:
                    seen.add(number)
                    ans += number
                elif number > end:
                    break
                j += 1
            i += 1
    return ans


data = read_input().split(",")
answer(1, part_1(data))
answer(2, part_2(data))
