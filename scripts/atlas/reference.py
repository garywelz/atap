"""Slow exhaustive-path reference implementation, used only by the tests.

Independent of networkx: plain adjacency dicts, explicit path enumeration, brute-force search.
Exponential; only for toy graphs. The tests require it to agree with atlas_profile.py on every fixture.
"""
from __future__ import annotations

from itertools import combinations


def adjacency(edges) -> dict:
    adj: dict = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set())
    return adj


def all_paths(adj: dict, s, t) -> list[tuple]:
    """Every simple path from s to t, as a tuple of vertices."""
    out, stack = [], [(s, (s,))]
    while stack:
        v, path = stack.pop()
        if v == t:
            out.append(path)
            continue
        for w in sorted(adj.get(v, ())):
            if w not in path:
                stack.append((w, path + (w,)))
    return sorted(out)


def dominators(adj: dict, s, t) -> set:
    """Vertices other than s and t that lie on every s->t path (empty if there is no path)."""
    paths = all_paths(adj, s, t)
    if not paths:
        return set()
    common = set(paths[0][1:-1])
    for p in paths[1:]:
        common &= set(p[1:-1])
    return common


def max_disjoint_paths(adj: dict, s, t) -> int:
    """Largest number of s->t paths that pairwise share no internal vertex (brute force)."""
    paths = all_paths(adj, s, t)
    inner = [frozenset(p[1:-1]) for p in paths]
    # A direct edge s->t has no internal vertices; it can appear once only (simple digraph).
    for k in range(len(paths), 0, -1):
        for combo in combinations(range(len(paths)), k):
            sets = [inner[i] for i in combo]
            if all(not (a & b) for a, b in combinations(sets, 2)):
                return k
    return 0
