"""Finite checks for the entropy argument, using Python and exact fractions."""
from fractions import Fraction as F
import json
from itertools import product
from math import comb
from pathlib import Path
from random import Random

rng=Random(53)
out={}

def disjoint(family):
    used=set()
    enlarged=set()
    weight=0
    count=0
    all_units=set()
    for j,k in sorted(family,key=lambda item:-item[1]):
        block=set(range(j,j+2*k))
        all_units.update(block)
        if used.isdisjoint(block):
            count+=1
            weight+=k
            used.update(block)
            enlarged.update(range(j-2*k,j+4*k))
    assert all_units<=enlarged
    assert len(used)==2*weight and len(all_units)<=6*weight
    return count,weight

checks=0
for choices in product(range(4),repeat=7):
    points=[(j,k) for j,k in enumerate(choices) if k]
    count,weight=disjoint(points)
    assert len(points)<=6*weight
    checks+=1
out['exhaustive_interval_families']=checks

checks=0
for _ in range(1200):
    K=rng.randint(1,12)
    J=rng.randint(K,K+50)
    M=rng.randint(50,350)
    starts=rng.sample(range(M),rng.randint(M//10+1,M))
    count,weight=disjoint([(j,rng.randint(K,J)) for j in starts])
    assert 60*weight>=M and 2*K*count<=M+2*J
    checks+=1
out['random_interval_families']=checks

# Dynamic counts of disjoint families with allowed lengths 2k.
checks=0
for K in range(1,8):
    for J in range(K,K+10):
        lengths=list(range(2*K,2*J+1,2))
        A=[[1]+[0]*15]
        for M in range(1,151):
            row=[1]
            for b in range(1,16):
                value=A[M-1][b]+sum(A[M-t][b-1] for t in lengths if t<=M)
                assert value<=comb(M+2*b,2*b)
                row.append(value)
                checks+=1
            A.append(row)
out['covering_counts']=checks

checks=0
for L in range(1,90):
    for base in [2,3,7,10]:
        for i in range(L):
            mid=F(1,3**((L+2)//3))
            left=F(1,base**i)
            right=F(1,base**(L-1-i))
            width=max(left,right,mid)
            assert (1+width)/(1+(left+right+mid)/12)>=1+mid/2
            checks+=1
out['clearance_bounds']=checks

checks=0
for base in [2,3,4,11]:
    for j in range(1,45):
        params=[F(rng.randint(-1000,1000),1000) for _ in range(j)]
        S=sum(t/base**i for i,t in enumerate(params))
        for i,t in enumerate(params):
            S=base*(S-t)
            assert S==sum(x/base**l for l,x in enumerate(params[i+1:]))
            assert abs(S)<=2
            checks+=1
out['pulled_back_translations']=checks

report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')