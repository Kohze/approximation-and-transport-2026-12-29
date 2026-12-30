"""Exact finite checks of nested interval counts and scale choices."""
from itertools import product
from fractions import Fraction as F
from random import Random
from math import comb
from pathlib import Path
import json

rng=Random(57)
out=dict(families=0,depths=0,component_estimates=0,scale_choices=0)

def verify(seq,A):
    out['families']+=1
    J=max(seq,default=0)
    if J==0:
        return
    L,p={},{}
    k=1
    while k<=J:
        active=[(i,j) for i,j in enumerate(seq) if j>=k]
        mask=sel=0
        for i,j in sorted(active,key=lambda pair:-pair[1]):
            bits=((1<<j)-1)<<i
            mask|=bits
            if not (sel&bits):
                sel|=bits
        assert mask.bit_count()<=3*sel.bit_count()
        L[k]=mask.bit_count()
        p[k]=(mask&~(mask<<1)).bit_count()
        assert k*p[k]<=L[k]
        out['depths']+=1
        if k>=A:
            h=k//A
            assert k*p[h]<=L[h]+A*(L[h]-L[k])
            out['component_estimates']+=1
        k*=A
    # In this small model the coefficient of k*p is 1 and the saving is 2/A.
    xi=F(A-1,A)
    last=k//A
    t=len(L)-1
    charges=[h*p[h]-F(2,A)*L[h] for h in L]
    assert min(charges)<=xi**t*(len(seq)+J)
    out['scale_choices']+=1

for seq in product(range(5),repeat=6):
    verify(seq,2)
for _ in range(1200):
    J=rng.randint(10,600)
    seq=[rng.choice([0,0,1,rng.randint(0,J)]) for i in range(500)]
    verify(seq,rng.randint(2,6))

checks=0
for l in range(1,151):
    for k in [1,2,3,7,10,20]:
        a=l//k
        x=F(1,2**k)
        placements=sum(comb(l+2*i,2*i) for i in range(a+1))
        assert placements*x**(2*a)<=(1-x)**(-l-1)
        checks+=1
out['placement_bounds']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')