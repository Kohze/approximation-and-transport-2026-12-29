"""Arithmetic checks for Sparse-Primes. No finite test proves the limits."""
from collections import Counter
from fractions import Fraction as F
from math import log
from random import Random
import json

R = Random(20261230)
counts = Counter()
a, b, delta, d, gamma = map(F, ['.040','.039','.035','.9999','.038'])
b0 = b - 3*(1-d)
assert b0 > gamma and b0 + delta*gamma == F('.04003')
assert max(1-a-b, F('.92')) + delta == F('.956') < 1-a
assert F('.84')-F('.245') > F('1.1')*2*F('.245')
assert 1-F('.16')/2 == F('.92') and F('.16')+F('.05')+delta == F('.245')

def prime(n):
    return n >= 2 and all(n % k for k in range(2, int(n**.5)+1))

primes = [n for n in range(2, 1000) if prime(n)]
def part(n, P):
    m = n
    for p in P:
        while m % p == 0:
            m //= p
    return n//m

for p in primes:
    T = [p] + [q for q in primes if q <= log(p)]
    for r in range(1, 2001):
        q = p*r
        s = part(r,T)
        t = r//s
        assert part(q,T) == p*s
        assert part(t,T) == 1
        assert F(part(q,T), q) == F(1,t)
        counts["cofactor_splits"] += 1
        if p > 2 and r % p == 0:
            counts["repeated_prime"] += 1

S = [2,11,65537]
assert all(prime(p) for p in S)
for p,q in zip(S,S[1:]):
    assert p < log(q)
for _ in range(20000):
    q = R.randrange(1,5000)
    for p in S:
        q *= p ** R.randrange(4)
    divs = [p for p in S if q%p == 0]
    if divs:
        p = max(divs)
        T = [p] + [j for j in primes if j <= log(p)]
        assert part(q,T) % part(q,S) == 0
        counts["largest_prime_tests"] += 1

def dist(n,m):
    r = n % m
    return min(r,m-r)

for _ in range(30000):
    x,y,u,v,w,A,B,C = [R.randrange(-200,201) for _ in range(8)]
    m = R.randrange(1,4000)
    assert B*(u*x + v*y - w*m) - v*(A*x + B*y - C*m) == (B*u-v*A)*x - (B*w-v*C)*m
    counts["eliminations"] += 1
    if A and C:
        c = abs(C)
        q = R.randrange(2,1000)
        assert dist(c*q*(A*x+B*m),c*m) <= c*abs(A)*dist(q*x,m)
        assert part(c*q,S) >= part(q,S)
        counts["affine_lifts"] += 1

print(json.dumps(counts, indent=2, sort_keys=True))
