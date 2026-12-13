import sys
from math import isqrt
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *

PINS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

TARGET_LIGHT = "2026"


def process_input(data):
    adj = defaultdict(set)
    for line in data:
        node, neighbors = line.split("-")
        for neighbor in neighbors.split(","):
            adj[node].add(neighbor)
            adj[neighbor].add(node)
    return adj


def corner_distances(adj):
    n = isqrt(len(adj))
    corners = [light for light in adj if len(adj[light]) == 2]
    distances = [bfs(corner, adj.__getitem__) for corner in corners]
    return n, corners, distances


def to_rc(light, dA, dB, n):
    r = (dA[light] + dB[light] - (n - 1)) // 2
    c = (dA[light] - dB[light] + (n - 1)) // 2
    return r, c


def shift(point, offset):
    return point[0] + offset[0], point[1] + offset[1]


@timed
def part_1(adj):
    n, _, distances = corner_distances(adj)
    return next(light for light in adj if all(d[light] == n - 1 for d in distances))


PINS = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}


@timed
def part_2(adj, pins=PINS):
    n, corners, distances = corner_distances(adj)
    for dA in distances:
        for b, dB in zip(corners, distances):
            if dA[b] != n - 1:
                continue
            print(dA)
            print(b, dB)
            pos = {p: to_rc(p, dA, dB, n) for p in pins}
            print("position:", pos)
            offset = (pins["1"][0] - pos["1"][0], pins["1"][1] - pos["1"][1])
            print(offset)
            if all(shift(pos[p], offset) == pins[p] for p in pins):
                x, y = shift(to_rc(TARGET_LIGHT, dA, dB, n), offset)
                return f"{x},{y}"


adj = process_input(lines(read_input()))
answer(1, part_1(adj))
answer(2, part_2(adj))
