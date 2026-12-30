"""Finite checks for Mixed-Fibers. The Euler bounds use floating-point logs."""
from collections import Counter
import json
from math import ceil, exp, log, prod
from random import Random

def factors(x):
    p = 2
    while p*p <= x:
        while x % p == 0:
            yield p
            x //= p
        p += 1
    if x > 1:
        yield x

counts = Counter()
rng = Random(20261230)
for T in range(3, 12):
    shell = {q: list(factors(q)) for q in range(ceil(exp(T)), ceil(exp(T+1)))}
    primes = set(p for f in shell.values() for p in f)
    c = {p: rng.random() for p in primes}
    eps = 0.9
    D = {q: sum(max(c[p]*log(p)-log(T),0) for p in f) for q,f in shell.items()}
    for q,f in shell.items():
        term = prod(min(1,T*p**(-c[p])) for p in f)
        assert abs(term - exp(-D[q])) < 1e-12
        counts["terms"] += 1
    upper = sum(-log(1-p**(-eps)*min(1,T*p**(-c[p]))) for p in primes)
    assert log(sum(exp(-D[q])*q**(-eps) for q in shell)) <= upper + 1e-10
    for i in range(16):
        h = i/16
        n = sum(D[q] <= h*log(q) for q in shell)
        assert n <= exp((h+eps)*(T+1)+upper)
        counts["euler_bounds"] += 1

for _ in range(3000):
    m = rng.randrange(1,21)
    # Finite strings with increasing cutoffs. The identity itself
    # applies without the asymptotic sparsity requirement.
    qs = sorted(rng.sample(range(100, 200000),8))
    f = {q:list(factors(q)) for q in qs}
    c = {p:rng.randrange(1,m+2) for row in f.values() for p in row}
    new = c.copy()
    for q in qs:
        T = int(log(q))
        for p in f[q]:
            new[p] = min(new[p],ceil((m+1)*log(T)/log(p)))
    for q in qs:
        T = int(log(q))
        D = sum(max(c[p]*log(p)/(m+1)-log(T),0) for p in f[q])
        gain = sum((c[p]-new[p])*log(p)/(m+1) for p in f[q])
        assert gain >= D-log(q)/(m+1)-1e-10
        counts["grid_updates"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
