"""Exact finite tests for the admissibility and overlap arguments in draft 64.

Run python language.py --full --workers 4. No third-party dependencies.
The tests exhaust small alphabets. They do not extrapolate in N or n.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


@lru_cache(maxsize=32000)
def endpoints(w):
    if not w:
        return F(0), F(1)
    a, b = endpoints(w[1:])
    return 1/(w[0]+b), 1/(w[0]+a)


@lru_cache(maxsize=32000)
def continuant(w):
    q, r = 1, 0
    for a in w:
        q, r = a*q+r, q
    return q


@lru_cache(maxsize=32000)
def levels(w):
    out = []
    for i, a in enumerate(w):
        l, r = w[:i][::-1], w[i+1:]
        x, y = endpoints(l)
        z, t = endpoints(r)
        lo, hi = a+x+z, a+y+t
        q = continuant(w)
        assert continuant(l)*continuant(r)*lo <= q <= continuant(l)*continuant(r)*hi
        out.append((lo, hi))
    return tuple(out)


@lru_cache(maxsize=32000)
def threshold(w):
    return max((a for a, _ in levels(w)), default=F(0))


@lru_cache(maxsize=32000)
def robust(w):
    return max((b for _, b in levels(w)), default=F(0))


def audit(w, N, counts):
    n = len(w)
    blocks = {(i, j): w[i:j] for i in range(n) for j in range(i+1, n+1)}
    entry = {k: threshold(t) for k, t in blocks.items()}
    for (i, j), v in entry.items():
        if j-i > 1:
            assert v >= max(entry[i+1, j], entry[i, j-1])
    assert threshold(w) == threshold(w[::-1])
    assert robust(w) == robust(w[::-1])
    # At equality the weak test accepts. Each piecewise constant state
    # in the closed band is represented by its left endpoint.
    cuts = {F(N), F(N+1)}
    cuts.update(v for v in entry.values() if N <= v <= N+1)
    cuts.update(v for t in blocks.values() if N <= (v := robust(t)) <= N+1)
    cuts.update(v for v, _ in levels(w) if N <= v <= N+1)
    prev = None
    for T in sorted(cuts):
        counts["states"] += 1
        # Direct inversion by first piece. Independently invert by last
        # piece, using cumulative sums and the last forbidden start.
        ok = {k: int(v <= T) for k, v in entry.items()}
        inv = [0]*(n+1)
        S = [0]*(n+1)
        for j in range(1, n+1):
            inv[j] = ok[0, j] - sum(inv[i]*ok[i, j] for i in range(1, j))
            last = max((i for i in range(j) if not ok[i, j]), default=-1)
            S[j] = 1 if last < 0 else S[last]
            assert S[j]-S[j-1] == inv[j] and S[j] in (0, 1)
        counts["positive" if inv[n] == 1 else "negative" if inv[n] == -1 else "zero"] += 1
        forbidden = [(i, j) for (i, j), bit in ok.items()
                     if not bit and ok[i+1, j] and ok[i, j-1]]
        for i, j in forbidden:
            counts["minimal_occurrences"] += 1
            r = j-i
            for k, (low, _) in enumerate(levels(w[i:j])):
                if low <= T:
                    continue
                assert w[i+k] >= N-1
                arm = w[i:i+k][::-1] if k >= r-k-1 else w[i+k+1:j]
                assert len(arm) >= (r-1)/2
                a, b = endpoints(arm[:-1])
                assert 0 < low-T <= b-a
        if n > 1 and inv[n]:
            assert all(any(i < k < j for i, j in forbidden) for k in range(1, n))
            occupied = set()
            for i, j in sorted(forbidden, key=lambda x: x[1]-x[0], reverse=True):
                if occupied.isdisjoint(range(i, j)):
                    occupied.update(range(i, j))
            assert 3*len(occupied) >= n, (w, T, forbidden, occupied)
            if len(forbidden) > 1:
                counts["overlapping_clusters"] += 1
        if ok[0, n] and robust(w) > T:
            counts["ambiguous"] += 1
            for i, (_, high) in enumerate(levels(w)):
                if high <= T:
                    continue
                r = min(i, n-1-i)
                lo, hi = levels(w[i-r:i+r+1])[r]
                assert lo <= T < hi
        if prev is not None:
            # Sandwich each increment between robust events (second
            # Bonferroni bound) and unrestricted arms (union bound).
            upper = lower = 0
            delta = int(prev < threshold(w) <= T)
            for i, (low, _) in enumerate(levels(w)):
                if prev < low <= T:
                    assert w[i] in (N-1, N)
                    upper += int(max(threshold(w[:i]), threshold(w[i+1:])) <= T)
                    lower += int(max(robust(w[:i]), robust(w[i+1:])) <= T)
            assert lower - lower*(lower-1)//2 <= delta <= upper
            assert lower == 0 or delta == 1
            counts["entry_events"] += delta
            counts["lower_events"] += lower
            counts["upper_events"] += upper
        prev = T
    counts["words"] += 1


def batch(job):
    N, n, first = job
    c = Counter()
    for tail in product(range(1, N+1), repeat=n-1):
        audit((first,)+tail, N, c)
    return (N, n), c


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--out", type=Path)
    opt = parser.parse_args()
    if not __debug__:
        raise SystemExit("Enable assertions")
    cases = [(3, 10), (4, 9), (5, 8), (6, 8), (7, 7), (8, 7)] if opt.full else [(3, 5), (4, 4)]
    results = {k: Counter() for k in cases}
    jobs = [(N, n, a) for N, n in cases for a in range(1, N+1)]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        for k, counts in pool.map(batch, jobs):
            results[k].update(counts)
            print(k, results[k]["words"], flush=True)
    for (N, n), c in results.items():
        assert c["words"] == N**n
        assert c["positive"]+c["negative"]+c["zero"] == c["states"]
    report = json.dumps([dict(N=N, n=n, **c) for (N, n), c in results.items()],
                        indent=2, sort_keys=True) + "\n"
    if opt.out:
        opt.out.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
