"""Moving boundary tests, using fractions and independent integer matrix products.

python boundary.py --workers 6 --full --out boundary.json
The finite tests address equalities, reversals and localization at entry.
They make no inference about the size of the limiting exceptional set.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from itertools import product
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import argparse
import json
from language import endpoints, levels, threshold, robust
from arms import test_value


@lru_cache(maxsize=24000)
def matrix(w):
    # Compose V_j in reading order, numerator (a + b z), denominator (q + r z).
    a, b, q, r = 0, 1, 1, 0
    for j in w:
        a, b, q, r = j*a+b, a, j*q+r, q
    assert b*q-a*r == (-1)**len(w)
    return a, b, q, r


@lru_cache(maxsize=24000)
def effective(w):
    vals = []
    for i, j in enumerate(w):
        a,b,q,r = matrix(w[:i])
        z = endpoints(w[i+1:])[0]
        ell = j+z+F(r,q)
        displacement = (-1)**i/(q*q*ell)
        vals.append(ell+displacement)
    return tuple(vals)


@lru_cache(maxsize=24000)
def beta(w):
    return max(effective(w), default=F(0))


def check_one(w, cnt):
    cuts = effective(w)
    assert threshold(w) <= beta(w) <= robust(w)
    assert beta(w[:-1]) <= beta(w)
    for i, (j, t) in enumerate(zip(w, cuts)):
        u,v = w[:i],w[i+1:]
        a,_,q,r = matrix(u)
        z = endpoints(v)[0]
        l = j+z+F(r,q)
        x = endpoints(w)[(i+1) % 2]
        assert t == l+x-F(a,q)
        assert abs(x-F(a,q))*q*q*l == 1
        if t < 3:
            continue
        cnt["tested_critical_values"] += 1
        # Probe both sides and exact equality at the predicted threshold.
        for b in (t-F(1,1000), t, t+F(1,1000)):
            g = test_value(u, j, z, b)
            assert (b-g)*(b-x+F(a,q)) == b*(b-t)
            assert (g <= b) == (t <= b)
            assert (g == b) == (t == b)
    cnt["words"] += 1


def center(w, i, cnt):
    tau, high = levels(w)[i]
    if tau < 3:
        return
    left, right = w[:i][::-1], w[i+1:]
    cnt["centers"] += 1
    entry = threshold(w) == tau
    sufficient = max(beta(left), beta(right)) <= tau
    assert not sufficient or entry
    if entry and not sufficient:
        cnt["strict_disagreement"] += 1
    # Compare both threshold tests at every site and at the center
    # threshold, not just at a prescribed mesh of cutoffs.
    for arm, direct in ((left, levels(w)[:i][::-1]), (right, levels(w)[i+1:])):
        for j, candidate in enumerate(effective(arm)):
            lo = direct[j][0]
            if j % 2:
                # Odd inner length realizes both minima at the same ends.
                assert (candidate <= tau) == (lo <= tau)
                assert (candidate == tau) == (lo == tau)
            if lo > tau:
                assert candidate > tau
            if candidate <= tau or lo > tau:
                continue
            assert j % 2 == 0
            cnt["site_disagreements"] += 1
            g = test_value(arm[:j], arm[j], endpoints(arm[j+1:])[0], tau)
            assert 0 < g-lo <= high-tau
            assert lo <= tau < g
            # At the remote end of a one-sided word, A need not pass.
            if threshold(arm) <= tau:
                z = endpoints(arm[j+1:])[0]
                v0,v1 = endpoints(arm[:j][::-1])
                assert v0 <= tau-arm[j]-z <= v1
                cnt["strip_witnesses"] += 1


def run_job(info):
    N, n, start = info
    cnt = Counter()
    for tail in product(range(1,N+1), repeat=n-len(start)):
        w = start+tail
        check_one(w, cnt)
        for i in range(1,n-1):
            center(w,i,cnt)
    return N,n,cnt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--out", type=Path)
    opt = parser.parse_args()
    if not __debug__:
        raise SystemExit("use assertions")
    cases = [(3,10), (4,9), (5,8), (6,7), (7,7), (8,6)] if opt.full else [(3,5),(5,4)]
    results = {k:Counter() for k in cases}
    jobs = [(N,n,s) for N,n in cases for s in product(range(1,N+1),repeat=2)]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        running = [pool.submit(run_job, info) for info in jobs]
        for idx, job in enumerate(as_completed(running)):
            N,n,cnt = job.result()
            results[N,n].update(cnt)
            if idx%5 == 0 or results[N,n]["words"] == N**n:
                print(idx+1,len(jobs), N,n,results[N,n]["words"],flush=True)
    for (N,n), cnt in results.items():
        assert cnt["words"] == N**n
    s=json.dumps([dict(N=N,n=n,**cnt) for (N,n),cnt in results.items()],
                 indent=2,sort_keys=True)+"\n"
    if opt.out:
        opt.out.write_text(s,encoding="utf-8")
    print(s)


if __name__=="__main__":
    main()
