"""Finite checks for the resolution estimate. Run with assertions enabled."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,log
from random import Random
import json

r=Random(51)
out={}
checks=0
for k in range(1,21):
    d=2*k
    for _ in range(100):
        masks=[(r.getrandbits(d+2),r.randint(1,50)) for t in range(40)]
        masks.extend([(1,1),((1<<(d+1))-1,2)])
        # Low bit is the final hit. Highest bit indicates a hit in old history.
        exact=sum(w for m,w in masks if m==1)
        total=0
        for i in range(1,d+1):
            total+=(-1)**(i-1)*sum(w for m,w in masks
                                   if m>>i<=1 and m%(1<<i)==(1<<i)-1)
        total+=sum(w for m,w in masks if m==(1<<(d+1))-1)
        assert exact==total
        checks+=1
out['weighted_expansions']=checks

checks=0
for K in [1,2,10,50,100,1000,10000]:
    for delta in [0.1,0.2,0.35,0.5,0.75,0.99]:
        c4=2*K+4
        alpha=delta/(7*log(c4))
        for b in range(10000,50001,2000):
            k=int(alpha*b)
            M=10*b*b
            R=0
            for i in range(2*k):
                h=2*(K+1)*(M+R)
                assert h>=K*(R+1+M)
                R+=h
            assert R<=M*c4**(2*k) and log(R)<=delta*b/2
            assert log(k*R)<min(delta*b,2*b/3)
            assert k*log(R)-M<=-b*b
            assert k*(log(R)-b)<=-alpha*b*b/3
            checks+=1
out['growth_bounds']=checks

# Integrate the one-dimensional torus model exactly via interval subtraction.
def volume(x,lo,hi):
    intervals=[]
    for q in range(lo,hi):
        radius=x/(q*q)
        for p in range(q+1):
            if gcd(p,q)==1:
                intervals.append((max(0,F(p,q)-radius),min(1,F(p,q)+radius)))
    last=0
    hit=F(0)
    for left,right in sorted(intervals):
        hit+=max(0,right-max(last,left))
        last=max(last,right)
    return 1-hit

checks=0
for lo in range(1,8):
    for x in [F(1,30),F(1,100),F(3,200),F(1,1000)]:
        P=[volume(x,lo,h) for h in range(lo,lo+40)]
        h=[(v-w)/v for v,w in zip(P,P[1:])]
        for j in range(1,len(P)):
            v=F(1)
            for i in reversed(range(j)):
                v/=1-h[i]
                assert P[i]/P[j]==v and 1<=v<=2
                checks+=1
out['rational_interval_ratios']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')