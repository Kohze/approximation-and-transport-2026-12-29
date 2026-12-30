"""Finite contact sets for the largest-interval comparison.

Take the original tent on [0,2]. At each contact t with tolerance f,
the open forced interval has radius b(t)-2*c*f if this is positive.
Enumerate every crossing of affine endpoints, vanishing radius and
exchange of largest radius. Check the ratio on all resulting pieces.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as F
import random
from cost import scan

def check(points,c):
    points=sorted(points)
    s=dict(points)
    assert s[1]>0 and len(points)==len(s)
    V=sum(abs(a[1]-b[1]) for a,b in zip(points,points[1:]))
    f=[(t,min(t,2-t),2*y) for t,y in points]
    radii=[(g,-z) for _,g,z in f]+[(F(0),F(0))]
    ends=[(t+p*g,-p*z) for t,g,z in f for p in (1,-1)]
    xmax=max(g/z for _,g,z in f)
    W={xmax}
    for E in [radii,ends]:
        for (u,p),(v,q) in combinations(E,2):
            if p==q:continue
            t=(u-v)/(q-p)
            if 0<t<xmax:W.add(t)
    times=sorted(W)
    prev=V
    y=[]
    for a in times:
        intervals=sorted((t-g+z*a,t+g-z*a) for t,g,z in f if g>z*a)
        end=F(-1)
        size=F(0)
        longest=F(0)
        count=0
        for L,R in intervals:
            if L>=end:count+=1
            size+=max(F(0),R-max(end,L))
            end=max(end,R)
            longest=max(longest,R-L)
        assert 0<=longest<=size<=2
        q=(size-longest)/(2*a)
        assert 0<=q<=prev,(points,a,q,prev)
        prev=q
        y.append(1-size/2)
        c["cells"]+=1
        c["multi"]+=int(count>1)
    price=scan(times,y)
    assert 2*price<=V
    c["examples"]+=1
    c["sharp_positive"]+=int(0<2*price==V)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--half",type=int,default=3)
    cli.add_argument("--choices",type=int,default=2)
    cli.add_argument("--trials",type=int,default=50)
    cli.add_argument("--seed",type=int,default=210603)
    a=cli.parse_args()
    assert __debug__ and a.half>=1
    rng=random.Random(a.seed)
    c=Counter()
    for n in range(1,a.half+1):
        for v in product(range(1,a.choices+1),repeat=2*n-1):
            check([(F(j,n),F(w)) for j,w in enumerate(v,1)],c)
        print(n,dict(c),flush=True)
    for k in range(a.trials):
        points=set([F(1)]+[F(rng.randrange(1,100),50) for _ in range(rng.randrange(2,12))])
        check([(x,F(rng.randrange(1,31),rng.randrange(1,31))) for x in sorted(points)],c)
        if k%1000==999:print("random",k+1,dict(c),flush=True)
    print("All checks passed.",dict(c),a)
