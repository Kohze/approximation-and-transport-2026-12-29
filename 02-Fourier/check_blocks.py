"""Arithmetic controls for the estimates in the Fourier paper.

Exact integral inequalities use the Mobius formula. A separate direct
FFT of reduced residue indicators cross-checks low moduli numerically.
These finite tests make no inference about the limit measure.
"""
from functools import lru_cache
from math import gcd,isqrt
from collections import Counter
import numpy as np

@lru_cache(maxsize=30000)
def divisors(n):
    lo=[j for j in range(1,isqrt(n)+1) if n%j==0]
    return lo+[n//j for j in reversed(lo) if n//j!=j]

@lru_cache(maxsize=30000)
def mobius(m):
    if m==1: return 1
    return -sum(mobius(x) for x in divisors(m) if x<m)

@lru_cache(maxsize=50000)
def ram_mod_gcd(m,g):
    return sum(h*mobius(m//h) for h in divisors(g))

def ram(m,k):
    return ram_mod_gcd(m,gcd(m,k))

def run():
    cnt=Counter()
    err=0.
    for m in range(2,513):
        coef=np.fft.fft([int(gcd(j,m)==1) for j in range(m)])
        for k,z in enumerate(coef):
            err=max(err,abs(z-ram(m,k)))
            cnt["residue coefficients"]+=1
    assert err<1e-9
    for P in [1,2,4,6,9,25,30,120,128,210,2310]:
        for R in [2,3,7,12,25,40]:
            mlist=[P*m for m in range(R,2*R) if mobius(m)]
            assert mlist
            for k in range(1,8193):
                absolute=sum(abs(ram(m,k)) for m in mlist)
                assert absolute<=2*R*len(divisors(k))**2*gcd(P,k)
                cnt["absolute Ramanujan sums"]+=1
        for X in [2**j for j in range(15)]:
            for r in [2,3,4,8,16]:
                moment=2*sum(gcd(P,k)**r for k in range(X,2*X))
                assert moment<=4*X*len(divisors(P))*P**(r-1)
                cnt["dyadic moments"]+=1
    print("Maximum FFT absolute error",float(err))
    print("Passed",dict(cnt))

if __name__=="__main__":
    run()
