import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def check(data, i, j):
    cnt = 0
    for x, y in neighbors8(data, i, j):
        if data[x][y] == "@":
            cnt += 1
        if cnt > 3:
            return False
    return True


@timed
def part_1(data):
    ans = 0
    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] == "@" and check(data, i, j):
                ans += 1
    return ans


@timed
def part_2(data):
    ans = 0
    while True:
        curr = 0
        for i in range(len(data)):
            for j in range(len(data[0])):
                if data[i][j] == "@" and check(data, i, j):
                    data[i][j] = "x"
                    curr += 1
        if curr == 0:
            break
        ans += curr
    return ans


data = [list(line) for line in lines(read_input())]
answer(1, part_1(data))
answer(2, part_2(data))
