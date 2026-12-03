from collections import deque
from heapq import heappop, heappush
from itertools import count


def _bfs(start, neighbors, goal):
    is_goal = goal if callable(goal) else lambda s: s == goal
    dist, parent = {start: 0}, {start: None}
    q = deque([start])
    while q:
        s = q.popleft()
        if goal is not None and is_goal(s):
            return dist, parent, s
        for n in neighbors(s):
            if n not in dist:
                dist[n], parent[n] = dist[s] + 1, s
                q.append(n)
    return dist, parent, None


def _dijkstra(starts, neighbors, goal):
    is_goal = goal if callable(goal) else lambda s: s == goal
    starts = starts if isinstance(starts, list) else [starts]
    tie = count()
    dist, parent = {}, {}
    pq = [(0, next(tie), s, None) for s in starts]
    while pq:
        d, _, s, prev = heappop(pq)
        if s in dist:
            continue
        dist[s], parent[s] = d, prev
        if goal is not None and is_goal(s):
            return dist, parent, s
        for n, w in neighbors(s):
            if n not in dist:
                heappush(pq, (d + w, next(tie), n, s))
    return dist, parent, None


def _path(parent, end):
    path = []
    while end is not None:
        path.append(end)
        end = parent[end]
    return path[::-1]


def bfs(start, neighbors, goal=None):
    """Distance to goal (None if unreachable), or {state: distance} if no goal."""
    dist, _, end = _bfs(start, neighbors, goal)
    if goal is None:
        return dist
    return dist[end] if end is not None else None


def bfs_path(start, neighbors, goal):
    """(distance, path) or (None, None)."""
    dist, parent, end = _bfs(start, neighbors, goal)
    return (dist[end], _path(parent, end)) if end is not None else (None, None)


def dijkstra(starts, neighbors, goal=None):
    """neighbors yields (state, cost). Returns (cost, goal_state), or {state: cost} if no goal."""
    dist, _, end = _dijkstra(starts, neighbors, goal)
    if goal is None:
        return dist
    return (dist[end], end) if end is not None else (None, None)


def dijkstra_path(starts, neighbors, goal):
    """(cost, path) or (None, None)."""
    dist, parent, end = _dijkstra(starts, neighbors, goal)
    return (dist[end], _path(parent, end)) if end is not None else (None, None)


def topsort(edges):
    """edges = {node: nodes that come after it}. Raises ValueError on a cycle."""
    nodes = set(edges).union(*edges.values())
    indeg = dict.fromkeys(nodes, 0)
    for targets in edges.values():
        for t in targets:
            indeg[t] += 1
    q = deque(n for n in nodes if indeg[n] == 0)
    order = []
    while q:
        n = q.popleft()
        order.append(n)
        for t in edges.get(n, ()):
            indeg[t] -= 1
            if indeg[t] == 0:
                q.append(t)
    if len(order) != len(nodes):
        raise ValueError("cycle")
    return order


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        self.parent[rb] = ra
        return ra != rb

    def same(self, a, b):
        return self.find(a) == self.find(b)

    def groups(self):
        out = {}
        for x in self.parent:
            out.setdefault(self.find(x), []).append(x)
        return list(out.values())
