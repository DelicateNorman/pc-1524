"""Exact stress tests: two pin colors, one-sided exposure and insertion.

A 3 by 2 rectangle with one extra leaf at each corner.  We rescale
weights by exp(beta) per edge and use integer r = exp(2 beta).
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

V = frozenset(range(6))
L = frozenset(range(6, 10))
E = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
all_edges = E + list(zip([0, 2, 3, 5], sorted(L)))
tiles = [frozenset(t) for t in [(0, 1), (1, 4), (1, 2, 4, 5), range(6)]]


def subsets(s):
    for mask in range(1 << len(s)):
        yield frozenset(i for i in s if (mask >> i) & 1)


def configs(s):
    for x in product([-1, 1], repeat=len(s)):
        yield dict(zip(sorted(s), x))


def graph(mask):
    parts = [frozenset([i]) for i in V | L]
    for i, (x, y) in enumerate(all_edges):
        if mask >> i & 1:
            block = frozenset().union(*(t for t in parts if x in t or y in t))
            parts = [t for t in parts if not block & t] + [block]
    return {i: t for t in parts for i in t}


graphs = [graph(k) for k in range(1 << len(all_edges))]
bit = {(x, y): 1 << i for i, e in enumerate(all_edges)
       for x, y in (e, e[::-1])}


@lru_cache(None)
def free(r, t):
    freq = Counter()
    tot = 0
    for s in configs(t):
        w = r ** sum(s[i] == s[j] for i, j in E if i in t and j in t)
        tot += w
        for i in t:
            for j in t:
                freq[i, j] += w * s[i] * s[j]
    return {e: Q(n, tot) for e, n in freq.items()}


def exits(a, b):
    return [(x, y) for x in a for y in b if (x, y) in bit]


def complement(r):
    count = 0
    for a in subsets(V):
        if not a:
            continue
        for b in subsets(V):
            if a & b or not b or exits(a, b):
                continue
            u = V - a - b
            g = free(r, u)
            rhs = sum(g[x, y] for _, x in exits(a, u) for _, y in exits(b, u))
            for x in a:
                for y in b:
                    assert 0 < free(r, V)[x, y] <= rhs
                    count += 1
    return count

def check(r):
    fail = Counter()
    seen = Counter()
    for tau in configs(L):
        pos = {x for x in L if tau[x] > 0}
        neg = L - pos
        z = 0
        target = Counter()
        for sigma in configs(V):
            s = sigma | tau
            w = r ** sum(s[i] == s[j] for i, j in all_edges)
            z += w
            for t in tiles:
                target[t] += w * sum(s[i] for i in t)**2
        group_z = Counter()
        group_moment = Counter()
        joint_z = Counter()
        joint_moment = Counter()
        total = Counter()
        den = hits = 0
        outputs = defaultdict(set)
        weights = {}
        contacts = {}
        for mask, c in enumerate(graphs):
            a = frozenset().union(*(c[i] for i in pos))
            b = frozenset().union(*(c[i] for i in neg))
            if a & b:
                continue
            components = set(c.values())
            loose = [t for t in components if not t & L]
            w = (r-1)**mask.bit_count() * (1 << len(loose))
            joint_z[a, b] += w
            den += w
            weights[mask] = w
            h = len(exits(a & V, b & V))
            contacts[mask] = h
            seen['consistent'] += 1
            hits += w*h
            # Recolor all components plus: every edge eligible.
            def discrepancy(vertices):
                trials = [i for i, e in enumerate(all_edges) if vertices.intersection(e)]
                return (r-1)*len(trials) - r*sum(mask >> i & 1 for i in trials)
            assert discrepancy(a)+discrepancy(b)-discrepancy(a | b) == (r-1)*len(exits(a, b))
            if h:
                eligible_crossing = [(i, j) for i, j in exits(a, b)
                                     if bool(c[i] & pos) == bool(c[j] & pos)]
                fail['unrecolored'] += len(eligible_crossing) != len(exits(a, b))
            fail['internal only'] += h != len(exits(a, b))
            for reach in (a, b):
                group_z[reach] += w
            for t in tiles:
                value = (len(a & t)-len(b & t))**2 + sum(len(u & t)**2 for u in loose)
                total[t] += w*value
                for reach in (a, b):
                    group_moment[reach, t] += w*value
                joint_moment[a, b, t] += w*value
            u = V - a - b
            for e in exits(a & V, u):
                for f in exits(u, b & V):
                    if c[e[1]] != c[f[0]]:
                        continue
                    assert not mask & bit[f]
                    new = mask | bit[f]
                    assert new ^ bit[f] == mask
                    assert (e, f) not in outputs[new]
                    outputs[new].add((e, f))
                    nxt = graphs[new]
                    assert nxt[e[0]] & pos and nxt[e[1]] & neg
                    seen['insertions'] += 1


        assert den == z and total == target
        for reach, w in group_z.items():
            for t in tiles:
                if not reach & t:
                    assert group_moment[reach, t] >= w*sum(free(r, t).values())
                    seen['one-sided'] += 1
        for (a, b), w in joint_z.items():
            for t in tiles:
                if not a & t or not b & t:
                    fail['both sets revealed'] += joint_moment[a, b, t] < w*sum(free(r, t).values())
        pre = 0
        for new, pairs in outputs.items():
            assert len(pairs) <= contacts[new] * (2*len(E))
            for e, f in pairs:
                old = weights[new ^ bit[f]]
                pre += old
                assert 2*weights[new] == (r-1)*old
                fail['no factor 2'] += weights[new] != (r-1)*old
        assert (r-1)*pre <= 4*len(E)*hits
    assert len(fail) == 4 and min(fail.values()) > 0
    print('r',r,'complement pairs',complement(r),dict(seen),'controls',dict(fail))


for ratio in [2, 5]:
    check(ratio)
