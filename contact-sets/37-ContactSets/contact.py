"""Check Cantor order, endpoint identities and clipping in Contact-Sets."""
from collections import Counter
import json
from random import Random

counts = Counter()
for N in (3, 5, 9, 15, 20):
    M = 8*N*N
    J = M // 4
    for v in range(2, 34):
        for u in range((v+1)//2, v+1):
            blocks = []
            for j in range(1, M+1):
                if (u*j + v-1)//v > len(blocks):
                    blocks.append([j])
                else:
                    blocks[-1].append(j)
                assert len(blocks[-1]) <= 2
                assert len(blocks)*v < u*j+v
                counts["prefixes"] += 1
            L = sum(b[0] <= J for b in blocks)
            assert L == (u*J+v-1)//v and 2*L <= len(blocks)
            mixed = [b for i in range(L) for b in (blocks[i], blocks[i+L])]
            order = [k for b in mixed + blocks[2*L:] for k in b]
            assert sorted(order) == list(range(1, M+1))
            idx = {k:i for i,k in enumerate(order)}
            assert all(idx[b[0]] + len(b) - 1 == idx[b[-1]] for b in blocks)
            loc = sorted(idx[b[0]] for b in blocks[:L])
            assert all(x+1 < y for x,y in zip(loc, loc[1:]))
            counts["orders"] += 1

R = Random(20261230)
for _ in range(50000):
    a, b = sorted([R.randrange(100), R.randrange(100)])
    x = R.randrange(-10, 110)
    if x <= a or b <= x:
        assert abs(2*x - a - b) - (b-a) == 2*min(abs(x-a), abs(x-b))
        counts["endpoint_identities"] += 1
    m = R.randrange(1, 21)
    f = [R.randrange(10) for _ in range(m)]
    u = [R.randrange(-10, 21) for _ in range(m)]
    v = [max(0, min(9, t)) for t in u]
    def d(x,y):
        return sum(abs(a-b) for a,b in zip(x,y))
    assert d(f,u) == d(f,v) + d(v,u)
    counts["projections"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
