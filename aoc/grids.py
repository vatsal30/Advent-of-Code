UP, RIGHT, DOWN, LEFT = (-1, 0), (0, 1), (1, 0), (0, -1)
DIRS4 = [UP, RIGHT, DOWN, LEFT]
DIRS8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ARROWS = {
    "^": UP, ">": RIGHT, "v": DOWN, "<": LEFT,
    "U": UP, "R": RIGHT, "D": DOWN, "L": LEFT,
    "N": UP, "E": RIGHT, "S": DOWN, "W": LEFT,
}


def in_bounds(g, r, c):
    if isinstance(g, dict):
        return (r, c) in g
    return 0 <= r < len(g) and 0 <= c < len(g[0])


def neighbors4(g, r, c):
    return [(r + dr, c + dc) for dr, dc in DIRS4 if in_bounds(g, r + dr, c + dc)]


def neighbors8(g, r, c):
    return [(r + dr, c + dc) for dr, dc in DIRS8 if in_bounds(g, r + dr, c + dc)]


def turn_right(d):
    return d[1], -d[0]


def turn_left(d):
    return -d[1], d[0]


def add(p, q):
    return tuple(a + b for a, b in zip(p, q))


def sub(p, q):
    return tuple(a - b for a, b in zip(p, q))


def manhattan(p, q):
    return sum(abs(a - b) for a, b in zip(p, q))


def show(g):
    for row in g:
        print("".join(map(str, row)))
