import sys
from pathlib import Path
import re

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def press(start, button):
    button = button[1:-1]
    if button == "oct":
        val = int(format(start, "o"))
    elif button == "bksp":
        val = start // 10
    elif button.startswith("*"):
        val = start * int(button[1:])
    elif button.startswith("/"):
        val = start // int(button[1:])
    elif "->" in button:
        ini, repl = button.split("->")
        val = int(str(start).replace(ini, repl))
    else:
        val = int(str(start) + button)
    if len(str(val)) > 4:
        return start
    return val


@timed
def part_1(data):
    seen = set()
    prev = {0}
    for _ in range(3):
        prev = {press(i, button) for i in prev for button in data}
        seen |= prev
    return sum(seen)


def part_2(data):
    seen = set()
    prev = {0}
    while prev:
        prev = {press(i, button) for i in prev for button in data} - seen
        seen |= prev
    return sum(seen)


data = read_input().split(" ")
answer(1, part_1(data))
answer(2, part_2(data))
