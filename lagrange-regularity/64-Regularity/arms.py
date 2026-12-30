"""Exact endpoint checks for the one-sided arm condition in draft 64.

Use python arms.py --out arms.json. The reference calculations use
rational endpoints. A finite run does not check the limiting densities.
"""
from language import endpoints, levels, threshold, robust
from fractions import Fraction as F
from collections import Counter
from itertools import product
from functools import lru_cache
import argparse
import json
from pathlib import Path


def branch(w, z):
    for a in reversed(w):
        z = 1/(a+z)
    return z


def test_value(u, j, z, t):
    x = branch(u, 1/(j+z))
    incoming = 1/(t-x)
    return j+z+branch(u[::-1], incoming)


@lru_cache(maxsize=60000)
def arm(w, t):
    return all(test_value(w[:i], j, endpoints(w[i+1:])[0], t) <= t
               for i, j in enumerate(w))


def check_word(w, t, out):
    b = arm(w, t)
    assert (robust(w) <= t) <= b <= (threshold(w) <= t)
    if b:
        assert arm(w[:-1], t)
        out["accepted"] += 1
    for i, j in enumerate(w):
        u, v = w[:i], w[i+1:]
        z0, z1 = endpoints(v)
        both = [test_value(u, j, z, t) for z in (z0, z1)]
        assert both[1]-both[0] >= (z1-z0)*(1-1/(t-1)**2)
        assert levels(w)[i][0] <= both[0] <= levels(w)[i][1]
        if threshold(w) <= t < both[0]:
            left, right = endpoints(u[::-1])
            assert left <= t-j-z0 <= right
            out["cylinder_witnesses"] += 1
        if levels(w)[i][0] <= t < levels(w)[i][1]:
            out["straddles"] += 1
        for r in range(i+1, len(w)):
            if not arm(w[:r], t) or both[0] <= t:
                continue
            lo, hi = endpoints(w[i+1:r])
            assert test_value(u, j, lo, t) <= t < test_value(u, j, hi, t)
            out["extension_witnesses"] += 1


def check_center(w, out):
    for i in range(1, len(w)-1):
        m, left, right = w[i], w[:i][::-1], w[i+1:]
        lo, hi = levels(w)[i]
        if lo < 3:
            continue
        # Compare the true outward-arm test with the moving boundary
        # formula at exact center entry and slightly above it.
        for b in (lo, lo+F(1, 200)):
            if max(threshold(left), threshold(right)) > b:
                continue
            out["center_cases"] += 1
            for u, v in ((left, right), (right, left)):
                for j, a in enumerate(u):
                    z = endpoints(u[j+1:])[0]
                    pre = u[:j]
                    true = a+z+min(branch(pre[::-1], 1/(m+y))
                                   for y in endpoints(v))
                    localized = test_value(pre, a, z, b)
                    assert abs(localized-true) <= (hi-lo+b-lo)
                    if (true <= b) != (localized <= b):
                        out["distinct_tests"] += 1
                        l, r = endpoints(pre[::-1])
                        assert l <= b-a-z <= r
                        assert abs(true-b) <= (hi-lo+b-lo)
                        assert abs(localized-b) <= (hi-lo+b-lo)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    opt = parser.parse_args()
    if not __debug__:
        raise SystemExit("enable assertions")
    reports = []
    for N, length in [(3, 6), (4, 5), (5, 5)]:
        out = Counter()
        for w in product(range(1, N+1), repeat=length):
            out["words"] += 1
            prev = False
            for k in range(9):
                t = F(N) + F(k, 8)
                check_word(w, t, out)
                assert prev <= arm(w, t)
                prev = arm(w, t)
            check_center(w, out)
        assert out["words"] == N**length
        reports.append(dict(N=N, length=length, **out))
        print(reports[-1], flush=True)
    if opt.out:
        opt.out.write_text(json.dumps(reports, indent=2, sort_keys=True)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
