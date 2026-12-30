"""Finite modular and dimension checks for Peak-Schedules."""
from collections import Counter
import cmath
from math import gcd
from random import Random
import json

R = Random(20261230)
counts = Counter()

# Compare direct counts to a full cyclic Fourier expansion.
for trial in range(2500):
    N = R.randrange(2, 80)
    c = R.randrange(1, N)
    while gcd(c, N) > 1:
        c = R.randrange(1, N)
    W = R.randrange(1, N + 5)
    D = R.randrange(1, N + 5)
    V = R.randrange(1, N)
    j = R.randrange(-2*N, N)
    inv = {h: pow(h, -1, N) for h in range(W, 2*W) if gcd(h, N) == 1}
    direct = sum((c * v * l - j) % N < V
                 for v in inv.values() for l in range(-D, D+1) if l)
    roots = [cmath.exp(2j * cmath.pi * x / N) for x in range(N)]
    geom = [sum(roots[(l*a) % N] for l in range(-D, D+1) if l)
            for a in range(N)]
    total = 0j
    for k in range(N):
        coeff = sum(roots[(-k * x) % N] for x in range(j, j+V)) / N
        total += coeff * sum(geom[(k*c*v) % N] for v in inv.values())
        if k:
            divs = Counter()
            for h, v in inv.items():
                a = ((k*c*v + N//2) % N) - N//2
                assert a and (a * h - k*c) % N == 0
                A = 1 << (abs(a).bit_length() - 1)
                assert abs(a*h) < 4*W*A
                assert (1 + W*A/N) * min(D, N/A) <= D + W + 1e-8
                divs[a*h] += 1
                counts["dyadic_divisor_pairs"] += 1
            for z, count in divs.items():
                assert count == sum(z % h == 0 for h in inv if
                    -(N//2)*h <= z <= ((N-1)//2)*h)
    assert abs(total - direct) < 1e-7
    counts["fourier_boxes"] += 1

for _ in range(5000):
    past = level = cost = 0
    for i in range(20):
        s = R.randrange(2, 99)
        z = R.randrange(s)
        new = max(1, level * R.randrange(500, 3000))
        assert level * 800 < new * (s + z)
        assert level * 400 < new * (s - z)
        cost += s*new - 100*level
        assert cost == s*new - past
        past += (100 - s)*new
        level = new
        counts["varying_height_steps"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
