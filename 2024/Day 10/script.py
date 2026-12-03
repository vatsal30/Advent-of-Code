import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import answer, find_all, grid, neighbors4, read_input


def trail_ends(g, r, c):
    if g[r][c] == 9:
        return [(r, c)]
    ends = []
    for nr, nc in neighbors4(g, r, c):
        if g[nr][nc] == g[r][c] + 1:
            ends += trail_ends(g, nr, nc)
    return ends


g = grid(read_input(), cast=int)
ends = [trail_ends(g, r, c) for r, c in find_all(g, 0)]
answer(1, sum(len(set(e)) for e in ends))
answer(2, sum(len(e) for e in ends))
