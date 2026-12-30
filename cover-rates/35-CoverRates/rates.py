"""Finite checks for Cover-Rates. Run with assertions enabled."""
from math import gcd
from fractions import Fraction
from random import Random
from collections import Counter
import json

rng = Random(20261230)
counts = Counter()

# Represent exactly all triples q j - M z = d for centres in a subinterval.
# Compare the two decompositions with the residue interval directly.
for _ in range(5000):
    M = rng.randrange(3, 140)
    U = 2 ** rng.randrange(6) * 3 ** rng.randrange(4)
    H = 2 ** rng.randrange(7)
    j0 = rng.randrange(M)
    j1 = rng.randrange(j0 + 1, M + 1)
    units = [j for j in range(j0, j1) if gcd(j, M) == 1]
    D = rng.randrange(1, M // 2 + 1)
    via_residue = set()
    via_inverse = set()
    for h in range(H, 2 * H):
        q = U * h
        G = gcd(q, M)
        g1 = gcd(U, M)
        g2, N = G // g1, M // G
        assert h % g2 == 0 and gcd(U // g1, N) == 1
        counts["gcd_splits"] += 1
        for j in units:
            r = q * j % M
            for d in (r, r - M):
                if 0 < abs(d) <= D:
                    via_residue.add((h, j, d))
        if N == 1:
            continue
        for l in range(1, D // G + 1):
            if gcd(l, N) != 1:
                continue
            for sign in (-1, 1):
                u = sign * l * pow(U // g1, -1, N) % N
                jstar = u * pow(h // g2, -1, N) % N
                first = j0 + (jstar - j0) % N
                js = range(first, j1, N)
                assert len(js) * M <= (j1 - j0) * G + M
                for j in js:
                    if gcd(j, M) == 1:
                        via_inverse.add((h, j, sign * l * G))
    assert via_inverse == via_residue
    counts["determinants"] += len(via_residue)
    counts["local_boxes"] += 1

for _ in range(10000):
    r = rng.randrange(65, 900)
    T = 1
    s = 0
    cost = Fraction(1, 2)
    for i in range(12):
        n = T * (r + rng.randrange(5))
        s += T
        cost += Fraction(n, 2) - T
        assert cost == Fraction(n - s, 2)
        assert cost / n >= Fraction(r - 2, 2 * (r - 1))
        T = n
        counts["history_steps"] += 1
    assert Fraction(11, 64) + Fraction(1, r) < Fraction(3, 16)
    assert Fraction(11, 64) - Fraction(1, r) > Fraction(5, 32)

for N in range(6, 250):
    m = N * N - N + 1
    for _ in range(200):
        # in units of one cell, a child is centred and has length <= 1/N
        x = rng.randrange(-3, m * 2 * N)
        y = x + rng.randrange(0, 5 * N)
        lo = max(0, -((N + 1 - x) // (2 * N)))
        hi = min(m - 1, (y - N + 1) // (2 * N))
        hits = max(0, hi - lo + 1)
        assert (hits - 1) * 2 * N <= y - x + 2
        counts["cell_intersections"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
