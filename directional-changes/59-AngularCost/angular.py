"""Finite audit of four ingredients of the directional comparison."""
import json
from itertools import product
from fractions import Fraction as F
from math import asin, sin, pi, isqrt, ceil, floor
from pathlib import Path
from random import Random

rng = Random(59)
out = {}
def ratio(t, n):
    # The four equal arcs in the oriented circle give 2/pi after normalization.
    dx = asin(t**0.5)/n
    s = 0
    for i in range(n):
        y = sin((i+0.5)*dx)**2
        s += max(0, t-y)/(2*(1+y))
    return (2/pi)*dx*s/(t**1.5)

values = []
for r in range(1, 21):
    t = 2.0**(-r)
    v = ratio(t, 8192)
    assert abs(v-ratio(t, 16384)) < 1e-8
    assert 0.18 < v < 0.23
    values.append(round(v, 10))
assert abs(v-2/(3*pi)) < 1e-7
out["example_scaled_integral"] = values

# Test all rational centres whose closed exclusions can meet a sampled parent.
checks = worst = 0
for B in [32, 36, 49, 64]:
    for level in range(1, 6):
        lo = 1 if level == 1 else isqrt(B**(level-2))+1
        hi = isqrt(B**(level-1))
        m = B**(level-1)
        for rep in range(18):
            h = rng.randrange(m)
            left, right, unit = F(h,m), F(h+1,m), F(1,m*B)
            bad = set()
            for offset in (F(0), F(rng.randrange(10001), rng.randrange(1,1024))):
                # offset - Q equals offset + Q.
                centres = {}
                for j in range(lo, hi+1):
                    r = F(1, B**2*j**2)
                    assert r <= unit
                    a = ceil((left-offset-r)*j)
                    b = floor((right-offset+r)*j)
                    for z in range(a,b+1):
                        x = offset+F(z,j)
                        centres[x] = max(centres.get(x, F(0)), r)
                assert len(centres) <= 3
                cs = sorted(centres)
                assert all(y-x >= F(1,m)
                           for x,y in zip(cs,cs[1:]))
                for x,r in centres.items():
                    children = {i for i in range(B)
                                if left+i*unit <= x+r and left+(i+1)*unit >= x-r}
                    assert len(children) <= 4
                    bad.update(children)
            assert B-len(bad) >= B-24
            worst = max(worst,len(bad))
            checks += 1
out["translated_parents"] = checks
out["max_deletions_observed"] = worst

# Hit intervals, reserved free times and remaining clear segments.
cuts = 0
for n in range(1,15):
    for k,T in [(1,1),(1,3),(2,2),(2,4),(3,3)]:
        for fail in product((False,True),repeat=n):
            kinds = [None]*n
            start = k
            hits = 0
            while start < n:
                i = next((v for v in range(start+T,n-k) if fail[v]), None)
                end = n if i is None else i-T
                for u in range(start,end):
                    if u < start+T or u >= n-k:
                        kinds[u] = 'ambient'
                    else:
                        assert not fail[u]
                        kinds[u] = 'clear'
                if i is None:
                    break
                assert all(kinds[v] is None for v in range(end,i+k))
                for u in range(end,i+k):
                    kinds[u] = 'hit'
                start = i+k
                hits += 1
            assert None not in kinds[k:]
            assert kinds.count('hit') == hits*(T+k)
            assert kinds.count('ambient') <= (hits+1)*T+k
            cuts += 1
out["hit_cuts"] = cuts

checks = 0
for rep in range(2000):
    p = rng.randint(2,15)
    L = rng.randint(20,250)
    k = rng.randint(p,50)
    T = 3*k
    mass = [rng.randrange(100) for _ in range(L)]
    classes = [list(range(r,L,p)) for r in range(p)]
    weight = lambda a: sum(mass[i] for i in a)
    group = max(classes,key=weight)
    assert p*weight(group) >= sum(mass)
    for i,j in zip(group,group[1:]):
        first = 2*T+(i+1)+k
        second = 2*T+(j+1)+k
        for err in (F(-1,8),F(1,8)):
            assert second-(first+err) >= p-F(1,4)
        checks += 1
out["marker_pairs"] = checks

result = json.dumps(out, indent=2, sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(result, encoding='utf-8')
print(result,end='')
