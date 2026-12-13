import sys
from pathlib import Path
import re
import operator
from math import prod

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *

OPS = {"+": operator.add, "*": operator.mul}


def symbols(data):
    return [x for x in re.findall(r"[+*]", data)]


def cols(data):
    n = len(data)
    return [
        ints(row.strip()) if i < n - 1 else symbols(row.strip())
        for i, row in enumerate(data)
    ]


@timed
def part_1(data):
    data = cols(data)
    ans = 0
    for j in range(len(data[0])):
        op = data[-1][j]
        if op == "+":
            result = 0
        else:
            result = 1
        for i in range(len(data) - 1):
            result = OPS[op](result, data[i][j])
        ans += result
    return ans


def part_2(data):
    width = len(data[0])
    ans = 0
    nums = []
    *rows, ops = data
    for j in range(width - 1, -1, -1):
        num = "".join(row[j] for row in rows).strip()
        if not num:
            continue
        nums.append(int(num))
        op = ops[j]
        if op != " ":
            ans += sum(nums) if op == "+" else prod(nums)
            nums = []
    return ans


data = lines(read_input())
answer(1, part_1(data))
answer(2, part_2(data))
