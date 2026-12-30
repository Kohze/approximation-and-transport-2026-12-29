"""Finite checks for drafts 15 and 16. Standard library only.
Integer arithmetic uses common units for lengths and coordinates.
These tests do not establish the asymptotic or measure statements.
"""
from itertools import product
from math import gcd
from collections import Counter
import sys

if not __debug__:
    sys.exit("Run without -O")
counts = Counter()

# Draft 15. One cost unit is 1/20. a=(s-D)/2 in these units.
for L, s, d, e, f, g in product(range(2, 10), (8, 12, 16), range(6), range(6), (0, 3, 11, 33), (0, 4, 17)):
    if d+e >= s:
        continue
    H = lambda t: min(t*d, f)+min(t*e, g)
    b = f+g+7
    twice = lambda t: 2*b-(s-d-e)*t-2*H(t)+40*max(0,t-L)
    excess = s*L - (2*b-f-g) - abs(d*L-f)-abs(e*L-g)
    assert twice(L) == -excess
    for t in range(20):
        assert twice(t)-twice(L) >= min(s-d-e,40-s-d-e)*abs(t-L)
        counts["lift and excess"] += 1

# Count ordered numerator pairs without any coprimality assumption.
for q,r in product(range(1,51), repeat=2):
    det = Counter(abs(a*r-b*q) for a,b in product(range(q+1),range(r+1)))
    det.pop(0)
    h = gcd(q,r)
    n = 0
    for k in sorted(det):
        assert k%h == 0 and det[k] <= 4*h
        n += det[k]
        assert n <= 4*k
        counts["determinant cutoffs"] += 1

# Draft 16. Check the actual score difference against the projection bound.
# C and all additional primes cancel.
def l1(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))
for L in range(1,6):
    for r,t,z in product(range(L+1),repeat=3):
        top = (t,L-t,z,L-z)
        tests = [(r,L-r,w,w) for w in (0,L)]
        for u in product(range(L+2), repeat=4):
            scores = [L-l1(u,e) for e in tests]
            assert -l1(u,top) <= max(scores)+2*abs(t-r)-abs(min(L,u[2])-z)
            counts["two-test projection"] += 1

for L in range(1,11):
    for x,y in product(range(2*L+1),repeat=2):
        j = [r for r in range(L+1) if abs(x-r)+abs(y-L+r)==abs(x+y-L)]
        assert j == list(range(max(0,min(x,L-y)),min(L,max(x,L-y))+1))
        for a in range(L+1):
            assert abs(x-a)+abs(y-L+a)-abs(x+y-L)==2*min(abs(a-r) for r in j)
            for b in range(a,L+1):
                wide = abs(x-a)+abs(y-L+b)-abs(x+y-L)
                assert wide >= -(b-a)
                if len(j)==1:
                    r = j[0]
                    assert wide == b-a+2*max(0,a-r,r-b)
                    counts["singleton including endpoints"] += 1
                counts["wide interval and defect"] += 1

# Finite version of the switch argument in terms of piece ranks.
# If a point misses every ordinary cover, each successive switch must
# address an already processed rank pair. The score admits a direct
# lower bound at that pair even after displacing both coordinates.
for N in range(2,9):
    for itinerary in product(range(2),repeat=N):
        for ranks in product(range(1,N+1),repeat=2):
            for n in range(1,N):
                u,v = itinerary[n-1:n+1]
                if u==v or ranks[u]>n or ranks[v]>n+1:
                    continue
                assert max(ranks)<=n+1
                p=min(ranks)
                # Coordinates in units of 1/(4*T_i). Each is within
                # one unit of the piece, and the narrow cover has radius 4.
                for displacement in (-1,1):
                    loss = 2*(abs(displacement)+abs(4+displacement))
                    assert 4*p-loss >= 4*(p-3)
                    counts["switch rank and margin"] += 1

# Rescaled tail allocation in the nonmicroscopic argument.
# Use base-2 exponents. epsilon=2^(-a), R=2^(16*a+8).
for a,C in product(range(1,20),range(1,21)):
    start = 24*(a+C)
    for k in range(1,1000):
        logL = start+(k-1)*(16*a+8)
        assert 8*(C+2*k*a) <= logL and 3*(C+(2*k-1)*a) <= logL
        counts["even and odd tail budgets"] += 1
# Moving a marker from a copy of relative span 1/T.
# With L = 2^k, T = 2^n, compare powers using integers only.
for n in range(8,101):
    for k in range(n,10*n):
        if k<=6*n:
            # L^-1/2 + 1/(4T) < L^-1/8
            assert 4*k >= k+8 and 8*n+16 > k+8
        else:
            # T L^-1/2 <= L^-1/3 and log-scale cost comparison
            assert 6*n <= k and k-2*n >= 2*k//3
        counts["two-scale movement"] += 1
for key,value in counts.items():
    print(f"{key}  {value:,}")
print(f"Passed  {sum(counts.values()):,} finite cases")
