"""Finite audit of the progression estimate in Fourier-Mixed, Section 8.
Python standard library only. Does not test any limiting assertion.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
from math import gcd,lcm
from cmath import exp,pi
from random import Random

def triple(N=20):
    n=0
    for q,r,d in product(range(1,N+1),repeat=3):
        L=lcm(q,r,d)
        steps=[L//q,L//r,L//d]
        m=gcd(q,d)*gcd(r,lcm(q,d))
        cnt=Counter((a-b+j)%L for a,b,j in product(*(range(0,L,s) for s in steps)))
        assert len(cnt)==L and set(cnt.values())=={m},(q,r,d)
        assert cnt[0]==q*r*d//L
        for W in (9,17,29,127):
            s=sum(v for k,v in cnt.items() if k and min(k,L-k)*W<=4*L)
            assert s*W<=8*q*r*d
        n+=q*r*d
    print(N**3,"denominator triples,",n,"phase triples, all multiplicities and nonzero bounds passed.")

def proj():
    rng=Random(72)
    worst=0
    count=0
    for n in range(2,91):
        z=[complex(rng.random()-.5,rng.random()-.5) for i in range(n)]
        phases=[exp(-2j*pi*i/n) for i in range(n)]
        power=[abs(sum(z[j]*phases[(k*j)%n] for j in range(n))/n)**2 for k in range(n)]
        for d in range(1,n+1):
            if n%d: continue
            c=[sum(z[j]*z[(j+r*n//d)%n].conjugate() for j in range(n))/n for r in range(d)]
            bound=sum(abs(v) for v in c)/d
            for k in range(d):
                left=sum(power[k::d])
                right=sum(c[r]*phases[(-r*k*(n//d))%n] for r in range(d))/d
                assert left<=bound+1e-12
                worst=max(worst,abs(left-right))
                count+=1
    assert worst<1e-12
    print(count,"finite Parseval projections, maximum absolute error",format(worst,".3g"))

def optimise():
    count=0
    sharp=0
    pairs=[(1+F(k,40),F(j,40)) for k in range(1,201) for j in range(41)]
    for k in range(1,201):
        t=1+F(k,40)
        pairs.append((t,max(1/t,(3-t)/2)))
    for t,D in pairs:
        # Max of the lower envelope of four affine functions on [0,1].
        lines=[(0,1-D),(-1,F(1)),(-max(3-t,F(0))/2,1-D/2),(t-1,F(0))]
        xs={F(0),F(1)}
        for (m,a),(n,b) in combinations(lines,2):
            if m!=n and 0<=(b-a)/(m-n)<=1: xs.add((b-a)/(m-n))
        score=lambda x:min(a+m*x for m,a in lines)
        best=max(map(score,xs))
        x=min(1/t,(2-D)/(1+t))
        assert best==score(x)==min(1-D,(t-1)/t,(t-1)*(2-D)/(1+t)),(t,D)
        assert (best==1-D)==(D>=max(1/t,(3-t)/2))
        assert best>=(1-D)*(1-1/t)
        count+=1
        sharp+=best==1-D
    print(count,"exact envelope computations,",sharp,"sharp cases, including all 200 threshold tests.")

if __name__=="__main__":
    triple()
    proj()
    optimise()
