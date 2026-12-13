import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


@timed
def part_1(data):
    # ans = 0
    # for kit in data:
    #     curr_max = 0
    #     bat1 = int(kit[0])
    #     for i in range(1, len(kit)):
    #         bat2 = int(kit[i])
    #         if bat2 > bat1:
    #             curr_max = max(curr_max, int(str(bat1) + str(bat2)))
    #             bat1 = bat2
    #         else:
    #             curr_max = max(curr_max, int(str(bat1) + str(bat2)))
    #     ans += curr_max
    # return ans
    ans = 0
    for kit in data:
        ans += best(kit, 2)
    return ans


def best(kit, k):
    ans = ""
    pos = 0
    n = len(kit)
    while len(ans) < k:
        remaining = k - len(ans) - 1
        window = kit[pos : n - remaining]
        max_pos = pos + window.index(max(window))
        ans += kit[max_pos]
        pos = max_pos + 1
    return int(ans)


@timed
def part_2(data):
    ans = 0
    for kit in data:
        ans += best(kit, 12)
    return ans


data = lines(read_input())
answer(1, part_1(data))
answer(2, part_2(data))
