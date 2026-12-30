"""Exact finite tests for Maximal-Profiles."""
from itertools import product
from math import gcd
from collections import Counter
import json
from random import Random

counts = Counter()
rng = Random(20261230)
for _ in range(5000):
    m = rng.randrange(1,8)
    weights = [rng.randrange(101) for _ in range(m)]
    tail = rng.randrange(101)
    b = [rng.randrange(13) for _ in range(m)]
    assert sum(b) <= 100
    envelope = 100*tail + sum(max(0,w-tail)*v for w,v in zip(weights,b))
    best = -1
    for use in product((0,1), repeat=m):
        y = [s*t for s,t in zip(use,b)]
        value = sum(v*w for v,w in zip(y,weights))+(100-sum(y))*tail
        best=max(best,value)
        counts["support_deletions"] += 1
    assert best == envelope

for P in range(1,64):
    for Q in range(1,64):
        if P & ~Q:
            w = [2] + [int(bool((P & ~Q) & (1<<j))) for j in range(6)]
            def four_times(mask):
                return 4+max(2*max(w[1:]),w[0]+max(w[j+1] for j in range(6) if mask & (1<<j)))
            assert four_times(P)==7 and four_times(Q)==6
            counts["separated_tails"] += 1

for _ in range(20000):
    M,q = rng.randrange(2,500),rng.randrange(2,500)
    D = rng.randrange(1,2*M)
    count = 0
    for j in range(M):
        a,b = divmod(q*j,M)
        for z in range(a-2,a+4):
            if 0 < abs(q*j-M*z) <= D:
                count += 1
    g = gcd(q,M)
    assert count == 2*(D//g)*g <= 2*D
    counts["determinant_boxes"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
