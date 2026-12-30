"""Exact finite analogues of the two transforms and the contact sets."""
from fractions import Fraction as F
import json
from pathlib import Path
from random import Random
from itertools import product

rng=Random(55)

def inverse(p,H):
    return [max(h/x for h,x in zip(H,col)) for col in zip(*p)]
def forward(p,W):
    return [min(w*x for w,x in zip(W,row)) for row in p]

out={}
checks=pairs=contacts=0
for _ in range(2500):
    m,n=rng.randint(2,7),rng.randint(2,10)
    p=[[F(rng.randint(1,30),rng.randint(1,30)) for j in range(n)]
       for i in range(m)]
    H=[F(rng.randint(1,20),rng.randint(1,20)) for i in range(m)]
    W=inverse(p,H)
    G=forward(p,W)
    assert all(v>=u for u,v in zip(H,G))
    assert inverse(p,G)==W
    assert forward(p,inverse(p,G))==G
    checks+=1
    ratios=[u/v for u,v in zip(*p[:2])]
    assert (forward(p[:2],inverse(p[:2],H[:2]))==H[:2])==(
                         min(ratios)<=H[0]/H[1]<=max(ratios))
    pairs+=1
    active=[{j for j in range(n) if W[j]*row[j]==g}
            for row,g in zip(p,G)]
    assert set.union(*active)==set(range(n))
    for k in range(4):
        C={j for j in range(n) if rng.getrandbits(1)}
        U=[w if j in C else 2*w for j,w in enumerate(W)]
        assert (forward(p,U)==G)==all(A&C for A in active)
        if forward(p,U)==G:
            assert [{j for j in range(n) if U[j]*row[j]==g}
                    for row,g in zip(p,G)]==[A&C for A in active]
        contacts+=1
out.update(closures=checks,two_tests=pairs,contact_tests=contacts)

# Exact samples in the squared first coordinate, including both axes and 1/2.
s=[F(i,1000) for i in range(1001)]
p=[[F(1)]*len(s),[4-3*x for x in s],[1+3*x for x in s]]
h=[F(1),F(3),F(3)]
for i,j in [(0,1),(0,2),(1,2)]:
    A,B=[p[i],p[j]],[h[i],h[j]]
    assert forward(A,inverse(A,B))==B
assert forward(p,inverse(p,h))==[F(6,5),F(3),F(3)]
out['three_norm_obstruction']='6/5'
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')