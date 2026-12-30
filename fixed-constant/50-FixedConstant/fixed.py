"""Finite checks for fixed-constant avoidance. Uses Python integers and Fractions."""
import json
from fractions import Fraction as F
from random import Random
from pathlib import Path
from itertools import product

rng=Random(50)
out={}
checks=0
for d in range(2,14,2):
    for _ in range(80):
        size=56
        # The newest event is bit zero, then d intervals, then the old mask.
        histories=[(rng.getrandbits(d+2),rng.randint(1,100)) for z in range(size)]
        def weight(yes,no):
            return sum(c for m,c in histories if (m&no)==0 and (m&yes)==yes)
        allmask=(1<<(d+2))-1
        exact=weight(1,allmask-1)
        total=0
        for i in range(1,d+1):
            total+=(-1)**(i-1)*weight(2**i-1,allmask-(2**(i+1)-1))
        total+=weight(2**(d+1)-1,1<<(d+1))
        assert exact==total
        checks+=1
out['weighted_interval_expansions']=checks

checks=0
for _ in range(1200):
    p=[F(1)]
    h=[F(rng.randint(0,20),1000) for i in range(12)]
    for v in h:
        p.append(p[-1]*(1-v))
    c=F(1)
    for i in reversed(range(len(h))):
        c/=1-h[i]
        assert p[i]/p[-1]==c
        checks+=1
out['conditional_factors']=checks

checks=0
for _ in range(150):
    lengths=[rng.randint(1,8) for i in range(rng.randint(2,9))]
    # Choose the least integer base for which the cover weight is at most one.
    b=2
    while sum(F(1,b**j) for j in lengths)>1:
        b+=1
    T=max(lengths)
    leaves=[1]*T
    for J in range(T,120):
        leaves.append(sum(leaves[J-l] for l in lengths))
        assert leaves[J]<=b**J
        checks+=1
out['variable_length_trees']=checks

checks=0
for m,n in product(range(1,6),repeat=2):
    for _ in range(200):
        # The normalized additive perturbation is 1/100 of the balanced vector.
        R=rng.randint(1,100)
        S=rng.randint(1,100)
        denom=R**m*S**n
        t=F(1,101*denom)
        u=F(1,100*denom)
        # At time tau with exp(tau)=S/t and error before expansion
        # bounded by t^(1+n/m) S^(-n/m), the error after expansion is <=t.
        err_power=t**(m+n)/S**n
        assert err_power*(S/t)**n==t**m
        assert S/(S/t)==t and t+t/100<=u
        checks+=1
out['norm_comparisons']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
