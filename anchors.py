"""Local anchor sensitivity on a strip; grid geometry and exponent checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

# 6 columns of two spins, five overlapping blocks. LSB at column 0, row 0.
sites = range(12)
blocks = [list(range(j, j+4)) for j in range(0, 10, 2)]
edges = [(i,i+1) for i in range(0,12,2)] + [(i,i+2) for i in range(10)]
faces = [[{a,b},{c,d},{a,c},{b,d}] for a,b,c,d in blocks]


def components(vertices, bonds):
    todo = set(vertices)
    labels = {}
    while todo:
        stack = [min(todo)]
        label = stack[0]
        while stack:
            v = stack.pop()
            if v not in todo:
                continue
            labels[v] = label
            todo.remove(v)
            for x,y in bonds:
                if v == x or v == y:
                    stack.append(x+y-v)
    return labels


def value(spins, coins):
    def sign(i):
        return 1 if spins >> i & 1 else -1
    open_edges = [(u,v) for j,(u,v) in enumerate(edges)
                  if coins >> j & 1 and sign(u) == sign(v)]
    ids = components(sites, open_edges)
    anchors = []
    for block, sides in zip(blocks, faces):
        local = components(block, [(x,y) for x,y in open_edges if x in block and y in block])
        spans = set.intersection(*[{local[i] for i in side} for side in sides])
        anchors.append(min(spans) if spans else min(block))
    mass = max(Counter(ids[v] for v in anchors).values())
    total = sum(sign(v) for v in anchors)
    if mass*4 > 3*len(anchors):
        assert 2*abs(total) >= len(anchors)
    return total, mass, tuple(anchors)


rng = Random(1524)
masks = [0, (1 << len(edges))-1] + [rng.getrandbits(len(edges)) for _ in range(8)]
n = 1 << len(sites)
success = moving = sharp = 0
for coins in masks:
    tab = [value(s, coins) for s in range(n)]
    for s,(total, mass, positions) in enumerate(tab):
        assert tab[n-1-s] == (-total, mass, positions)
        success += mass >= 4
        for i in sites:
            val, _, new_positions = tab[s ^ (1 << i)]
            affected = 0
            for j,b in enumerate(blocks):
                if i not in b:
                    assert positions[j] == new_positions[j]
                else:
                    affected += 1
            assert abs(val - total) <= 2*affected
            moving += positions != new_positions
            sharp += abs(val-total) > 2
assert min(success, moving, sharp) > 0
print('strip', len(masks)*n, 'successes', success, 'moving anchors', moving,
      'single-contribution bound violated', sharp)

for k,m in product([2,3,5,6,11],[3,5,6,13]):
    side = (m+3)*k+1
    centers = [(2+j)*k for j in range(m)]
    assert centers[0]-2*k == 0 and centers[-1]+2*k == side-1
    intervals = [set(range(c-k,c+k+1)) for c in centers]
    assert all(len(a & b) == k+1 for a,b in zip(intervals,intervals[1:]))
    assert max(Counter(x for t in intervals for x in t).values()) == 3
    if m % 2:
        # (-mk/2,mk/2] partitioned into m translated copies of (-k/2,k/2]
        target = list(range((-m*k)//2+1, (m*k)//2+1))
        covered = [j*k+x for j in range(-(m//2),m//2+1)
                   for x in range((-k)//2+1,k//2+1)]
        assert covered == target
for d,alpha,log_power in [(2,Q(7,4),Q(15,8)),(3,Q(1,36),Q(109,108)),
                           (2,Q(2),Q(2)),(3,Q(3),Q(2))]:
    log_radius = Q(1,d)
    assert log_power - alpha*log_radius == d*log_radius == 1
    if alpha == Q(1,36):
        assert (2*d*(d-1) + 2*d)*alpha - Q(1,2) == 0
print('grid margins, overlaps and powers passed')
