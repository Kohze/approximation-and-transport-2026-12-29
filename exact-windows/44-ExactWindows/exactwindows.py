"""Arithmetic checks for the exact approximation draft."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod,lcm
from pathlib import Path
from random import Random
import json

def primes(n):
    return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,p))]

def phi(n):
    return sum(gcd(k,n)==1 for k in range(1,n+1))

out={}
count=equal=0
for m,q in product(range(2,46),repeat=2):
    d=gcd(m,q)
    u,v=m//d,q//d
    h=u*v
    factors=primes(d)
    freq=[0]*(d*h)
    for j,z in product(range(m),range(q)):
        if gcd(j,m)==gcd(z,q)==1:
            freq[(j*v-z*u)%(d*h)]+=1
    for k,c in enumerate(freq):
        predicted=d if gcd(k,h)==1 else 0
        for p in factors:
            predicted=predicted//p*(p-1 if h%p==0 or k%p==0 else p-2)
        assert c==predicted
        count+=1
        equal+=m==q
out.update(residue_classes=count,equal_denominator_classes=equal)

count=0
for h in range(1,151):
    rad=prod(primes(h))
    div=[d for d in range(1,rad+1) if rad%d==0]
    for cut in div:
        D=[d for d in div if d<=cut]
        G=sum(F(1,phi(d)) for d in D)
        A={}
        for d in reversed(D):
            A[d]=F((-1)**len(primes(d)),phi(d))/G-sum(A[e] for e in A if e%d==0)
            assert abs(A[d])<=1
        assert A[1]==1
        assert sum(A[d]*d*A[e]*e/lcm(d,e) for d,e in product(D,repeat=2))==1/G
        count+=1
out['sieve_forms']=count

rng=Random(440)
checks=0
for _ in range(80000):
    L=rng.randrange(1,500)
    R=rng.randrange(12*L,100*L)
    x=rng.randrange(-R+10*L,R-11*L+1)
    r=rng.randrange(1,200*L)
    center=rng.randrange(x-r,x+L+r+1)
    overlap=min(R,center+r)-max(-R,center-r)
    assert overlap>=min(r,L)
    checks+=1
out['window_charges']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
