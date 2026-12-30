"""Finite checks for rank grouping, plane costs and interpolation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, comb
from pathlib import Path
from random import Random
import json

def primitive(v):
    d=gcd(*v)
    if not d:
        return None
    if next(u for u in v if u)<0:
        d=-d
    return tuple(u//d for u in v)

def add(space,v):
    for row in space:
        i=next(i for i,x in enumerate(row) if x)
        if v[i]:
            v=primitive([x*row[i]-y*v[i] for x,y in zip(v,row)])
            if v is None:
                return space
    i=next(i for i,x in enumerate(v) if x)
    result=[v]
    for row in space:
        result.append(primitive([x*v[i]-y*row[i] for x,y in zip(row,v)]))
    return tuple(sorted(result, reverse=True))

rng=Random(49)
subsets=planes=spaces=0
for dim in range(3,7):
    points=sorted(set(primitive(v) for v in product((-1,0,1),repeat=dim) if any(v)))
    for trial in range(30):
        E=rng.sample(points,rng.randint(6,11))
        counts=Counter()
        bases=Counter()
        generated=[()]
        for v in E:
            generated+=[add(space,v) for space in generated]
        for bits,space in enumerate(generated):
            n=bits.bit_count()
            counts[space]+=(-1)**n
            bases[space]+=int(len(space)==n)
            subsets+=1
        assert sum(counts.values())==0
        pairs=excess=0
        for space,b in counts.items():
            r=len(space)
            assert 0<=b*(-1)**r<=bases[space]
            spaces+=1
            if r==2:
                t=sum(add(space,v)==space for v in E)
                assert b==t-1
                assert bases[space]==comb(t,2)
                pairs+=bases[space]
                excess+=comb(t-1,2)
                planes+=1
        assert pairs==comb(len(E),2)
        assert pairs-sum(b for s,b in counts.items() if len(s)==2)==excess

def recover(vals):
    # Interpolate f(0)=0, f(i)=vals[i-1] by ordinary elimination.
    N=len(vals)
    a=[[F(i**r) for r in range(1,N+1)]+[v] for i,v in enumerate(vals,1)]
    for i in range(N):
        a[i]=[x/a[i][i] for x in a[i]]
        for k in range(N):
            if k!=i:
                a[k]=[x-y*a[k][i] for x,y in zip(a[k],a[i])]
    return [r[-1] for r in a]
cases=0
for D in range(3,12):
    for j in range(1,11):
        u=[F(rng.randrange(-1000,1001),2**(j*r)) for r in range(1,D)]
        vals=[sum(t*i**r for r,t in enumerate(u,1)) for i in range(1,D)]
        assert recover(vals)==u
        cases+=1

out=dict(subsets=subsets,planes=planes,spans=spaces,interpolations=cases)
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
