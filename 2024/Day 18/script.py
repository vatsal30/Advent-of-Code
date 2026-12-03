import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import DIRS4, answer, bfs, binary_search, ints, lines, read_input


def shortest(walls, size):
    def neighbors(p):
        for dx, dy in DIRS4:
            x, y = p[0] + dx, p[1] + dy
            if 0 <= x < size and 0 <= y < size and (x, y) not in walls:
                yield x, y
    return bfs((0, 0), neighbors, (size - 1, size - 1))


points = [tuple(ints(line)) for line in lines(read_input())]
size, first = (71, 1024) if len(points) > 100 else (7, 12)  # example uses 7 and 12

answer(1, shortest(set(points[:first]), size))
k = binary_search(lambda k: shortest(set(points[:k]), size) is None, first, len(points) + 1)
answer(2, "%d,%d" % points[k - 1])
