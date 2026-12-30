"""Finite checks for the volume comparison and conditional counts."""
import json
from math import comb
from fractions import Fraction as F
from random import Random
from itertools import product
from pathlib import Path

rng=Random(58)
out={}
checks=0
for _ in range(3000):
    cells=rng.randint(2,80)
    targets=rng.randint(1,100)
    total=0
    capacity=[0]*cells
    multiplicity=rng.randint(1,10)
    per=rng.randint(1,min(20,cells*multiplicity))
    for t in range(targets):
        flags=set()
        hits={}
        for i in range(per):
            j=rng.randrange(cells)
            if hits.get(j,0)==multiplicity:
                j=next(h for h in range(cells) if hits.get(h,0)<multiplicity)
            hits[j]=hits.get(j,0)+1
            flags.add(j)
        for j in flags:
            capacity[j]+=1
        total+=len(flags)
    occupied=sum(int(v>0) for v in capacity)
    assert total==sum(capacity)
    assert occupied*max(capacity)*multiplicity>=targets*per
    checks+=1
out['incidence_counts']=checks

checks=0
for m,n,k in product(range(1,7),range(1,7),range(1,13)):
    N,D,d=m*n,m+n,m*m+n*n-1
    rho=F(1,2**(D*k))
    T,l=20*k,rng.randint(1,200)
    abundance=rho**d * 2**(D*N*T)
    volume=rho**d / 2**(D*N*l)
    assert abundance/volume==2**(D*N*(T+l))
    checks+=1
out['cancellation_identities']=checks

checks=0
for n in range(2,10):
    for T in range(1,n):
        for p,q in product(range(2**n),repeat=2):
            j=next((i for i in range(T,n) if p&(1<<i)),n)
            end=max(j,q.bit_length())
            a=min(j-T,T)
            b=j-T-a
            assert p&(((1<<b)-1)<<a)==0
            assert q>>end==0
            if end>j:
                assert p&(1<<j) and q&(1<<(end-1))
            assert 0<=b and a+b+T+(end-j)+(n-end)==n and a+T<=2*T
            checks+=1
out['free_window_cuts']=checks

checks=0
for k in range(2,20):
    for _ in range(1000):
        points=sorted(set(rng.randrange(200) for i in range(rng.randint(1,90))))
        select=[]
        full=set()
        for i in points:
            full.update(range(i,i+k))
            if not select or select[-1]+k<=i:
                select.append(i)
        L=len(full)
        p=sum(int(i-1 not in full) for i in full)
        assert k*p<=L<=3*k*len(select)
        # Earliest disjoint intervals cover every start.
        assert all(any(i<=t<i+k for i in select) for t in points)
        assert len(points)<=k*len(select)
        q=len(select)
        x=F(1,2**k)
        assert comb(200,q)*x**q<=(1+x)**200
        alpha=F(rng.randint(1,99),100)
        eps=(1-alpha)/8
        assert (2*eps-1+alpha)*k*q<=-5*eps*k*q
        checks+=1
out['covering_charges']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')