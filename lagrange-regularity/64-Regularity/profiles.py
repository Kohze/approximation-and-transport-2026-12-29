"""Independent exact checks of truncated slope profiles in draft 64.

Use python profiles.py --limit 16 --out profiles.json.
No numerical quadrature or external packages are used.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, factorial
from pathlib import Path
import argparse
import json


@lru_cache(None)
def divisors(n):
    return [i for i in range(1, n+1) if n % i == 0]


@lru_cache(None)
def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n) if d < n)


@lru_cache(None)
def residues(q):
    return [F(a, q) for a in range(q) if gcd(a, q) == 1]


def multiplicity(q, l, d):
    # Include-exclude on the complete residue grids. The unrestricted
    # sum has image size lcm(a,b), with gcd(a,b) preimages per point.
    return sum(mobius(q//a)*mobius(l//b)*gcd(a, b)
               for a in divisors(q) for b in divisors(l) if lcm(a, b) % d == 0)


def moments(profile):
    # On each interval the graph is a straight line. Record changes in
    # slope on the positive half-line, including flat tops at the origin.
    slopes = Counter()
    height = F(0)
    for (q, l), n in profile.items():
        a, b = F(1, q*q), F(1, l*l)
        height += 2*n*min(a, b)
        slopes[abs(a-b)] -= n
        slopes[a+b] += n
    x, y, slope = F(0), height, 0
    values = {p: F(0) for p in (1, 2, 3)}
    for t, change in sorted(slopes.items()):
        z = y + slope*(t-x)
        assert 0 <= z <= y
        for p in values:
            values[p] += 2*(t-x)*sum(y**k*z**(p-k) for k in range(p+1))/(p+1)
        x, y = t, z
        slope += change
    assert y == slope == 0
    return height, values


@lru_cache(None)
def fourboxes(denoms):
    # The integral of a product of two centered box convolutions
    # is the four-box convolution at zero. Use inclusion-exclusion
    # for the volume of a clipped simplex and differentiate once.
    sides = [F(1, q*q) for q in denoms]
    return sum((-1)**sum(bits)*max(F(0), sum((1-2*b)*a
                for a, b in zip(sides, bits)))**3
                for bits in product(range(2), repeat=4))/factorial(3)


def direct_second(profile):
    return sum(u*v*fourboxes(tuple(sorted(i+j)))
               for i, u in profile.items() for j, v in profile.items())


def check(limit):
    profiles = defaultdict(Counter)
    pairs = 0
    for q in range(1, limit+1):
        for l in range(1, q+1):
            direct = Counter((x+y) % 1 for x in residues(q) for y in residues(l))
            for d in divisors(lcm(q, l)):
                n = multiplicity(q, l, d)
                assert n >= 0
                assert all(direct[x] == n for x in residues(d))
                if n:
                    profiles[d][q, l] = (2 if l != q else 1)*n
            pairs += sum(direct.values())*(2 if l != q else 1)
    assert pairs == sum(len(residues(q)) for q in range(1, limit+1))**2
    total = Counter()
    diagonal = F(0)
    by_center = {}
    for d, profile in sorted(profiles.items()):
        height, m = moments(profile)
        assert m[2] == direct_second(profile)
        assert m[1] == sum(F(4*n, q*q*l*l) for (q, l), n in profile.items())
        if d == 1:
            assert height == sum(F(2*len(residues(q)), q*q) for q in range(1, limit+1))
        count = len(residues(d))
        for p in m:
            total[p] += count*m[p]
        diagonal += count*sum(n*fourboxes(tuple(sorted(i+i))) for i, n in profile.items())
        by_center[str(d)] = {"height": str(height), "centers": count,
                             "squared_integral": str(m[2])}
    assert total[1] == (sum(F(2*len(residues(q)), q*q) for q in range(1, limit+1)))**2
    if limit > 1:
        assert diagonal < total[2]
    return {"limit_inclusive":limit, "ordered_pairs":pairs,
            "rational_phases":sum(len(residues(d)) for d in profiles),
            "integrals":{str(k):str(v) for k, v in total.items()},
            "sum_before_grouping_p2":str(diagonal),
            "by_denominator":by_center}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=16)
    parser.add_argument("--out", type=Path)
    opt = parser.parse_args()
    assert opt.limit >= 1
    r = check(opt.limit)
    print(r["ordered_pairs"], r["rational_phases"],
          {p:float(F(v)) for p,v in r["integrals"].items()},
          float(F(r["sum_before_grouping_p2"])))
    if opt.out:
        opt.out.write_text(json.dumps(r, indent=2, sort_keys=True)+"\n", encoding="utf-8")
