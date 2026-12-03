import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import DIRS4, answer, dijkstra, find, grid, read_input


def moves(g, state, sign):
    r, c, d = state
    dr, dc = DIRS4[d]
    if g[r + sign * dr][c + sign * dc] != "#":
        yield (r + sign * dr, c + sign * dc, d), 1
    yield (r, c, (d + 1) % 4), 1000
    yield (r, c, (d - 1) % 4), 1000


g = grid(read_input())
start, end = find(g, "S"), find(g, "E")

# Search from the start forwards and from the end backwards.
# A tile is on a best path if the two costs add up to the best cost.
from_start = dijkstra((*start, 1), lambda s: moves(g, s, 1))
from_end = dijkstra([(*end, d) for d in range(4)], lambda s: moves(g, s, -1))
best = min(from_start.get((*end, d), float("inf")) for d in range(4))
tiles = {(r, c) for (r, c, d), cost in from_start.items() if cost + from_end.get((r, c, d), float("inf")) == best}

answer(1, best)
answer(2, len(tiles))
