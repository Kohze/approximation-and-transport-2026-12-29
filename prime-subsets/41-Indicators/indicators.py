"""Finite simulated price changes and exact rational endpoint checks."""
from fractions import Fraction as F
from collections import Counter
import json
from math import log
from random import Random

rng = Random(20261230)
counts = Counter()
for rep in range(5000):
    m = rng.randint(8,40)
    prices = [rng.randrange(101) for i in range(m)]
    after = [rng.randrange(1+c) for c in prices]
    drop = [x-y for x,y in zip(prices,after)]
    tol = rng.randrange(1,70)
    keep = [d <= tol for d in drop]
    for j in range(7):
        a = [rng.randrange(20) for i in range(m)]
        h = sum(a)
        if not h:
            continue
        loss = sum(x*y for x,y in zip(a,drop))
        omit = sum(x for x,u in zip(a,keep) if not u)
        assert omit*tol <= loss <= omit*100+tol*(h-omit)
        counts["thresholds"] += 1

for _ in range(20000):
    u = F(rng.randrange(100,300),100)
    t = F(rng.randrange(100,300),100)
    d = F(rng.randrange(0,100),100)
    a = F(rng.randrange(1,100),100)*u
    assert (1+a+d-t)/(1+a) <= (1+u+d-t)/(1+u)
    counts["bin_comparisons"] += 1
    h = u+d-t
    if 0 <= h <= 1:
        l = F(rng.randrange(101),100)
        assert t+l-(u+(1-h)*l) <= d
        counts["lower_comparisons"] += 1

primes = [p for p in range(2,200) if all(p%q for q in range(2,p))]
for _ in range(1000):
    rows = [[rng.choice(primes) for j in range(rng.randrange(2,15))] for i in range(10)]
    c = {p:rng.random() for p in primes}
    a = c.copy()
    T = [int(sum(log(p) for p in row)) for row in rows]
    for row,t in zip(rows,T):
        for p in row:
            a[p] = min(a[p],log(max(t,2))/log(p))
    for row,t in zip(rows,T):
        left = sum(max(c[p]*log(p)-log(max(t,2)),0) for p in row)
        right = sum((c[p]-a[p])*log(p) for p in row)
        assert left <= right + 1e-10
        counts["simultaneous_price_updates"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
