"""Finite checks for the compact pressure argument."""
from collections import Counter
from itertools import product, combinations
from math import log
from fractions import Fraction as F
from random import Random
from pathlib import Path
import json

rng=Random(60)
out={}

# Finite analogue of the joint smoothing step.
# Each centre i can use two consecutive sites in a cycle.
# Its input weight is the sum of site weights on that pair,
# so taking the two possible shifts sends the input mass to
# the whole target up to the one-dimensional comparison factor.
def erode(S,j,n):
    def nb(x):
        return x[:j]+((x[j]+1)%n,)+x[j+1:]
    return {x for x in S if nb(x) in S}

def tuples(n,p):
    return list(product(range(n),repeat=p))

def mass(points,weights):
    total=0
    for x in points:
        w=1
        for i,j in enumerate(x):
            w*=weights[i][j]
        total+=w
    return total

checks=0
nonempty=0
for n,p in ((3,2),(4,3),(3,4)):
    X=tuples(n,p)
    for it in range(512):
        H=[[rng.randrange(1,20) for _ in range(n)] for _ in range(p)]
        U=[[h[i]+h[(i+1)%n] for i in range(n)] for h in H]
        if n==3 and p==2:
            Y={x for i,x in enumerate(X) if it & (1<<i)}
        else:
            prob=rng.uniform(0.35,1)
            Y={x for x in X if rng.random()<prob}
        S=Y
        for j in range(p):
            E=erode(S,j,n)
            assert mass(E,H[:j]+U[j:]) <= 2*mass(S,H[:j+1]+U[j+1:])
            S=E
        R=Y
        for j in reversed(range(p)):
            R=erode(R,j,n)
        assert S==R and mass(S,U)<=2**p*mass(Y,H)
        nonempty+=bool(S)
        checks+=1
out["joint_targets"]=checks
out["nonempty_erosions"]=nonempty

# For a finite model of bounded bin overlap, choose the largest
# weight at each occupied cube, then the best residue class.
checks=0
for _ in range(1200):
    bins={}
    for i in range(rng.randrange(1,100)):
        x=(rng.randrange(10),rng.randrange(10))
        bins.setdefault(x,set()).add(2*x[0]-x[1]+rng.randint(-2,2))
    raw=sum(2**(j+16) for s in bins.values() for j in s)
    spacing=rng.randint(2,7)
    byclass=Counter()
    for x,s in bins.items():
        byclass[tuple(i%spacing for i in x)]+=2**(max(s)+16)
    best=max(byclass,key=byclass.get)
    retained=[x for x in bins if tuple(i%spacing for i in x)==best]
    assert byclass[best]*5*spacing**2>=raw
    assert all(max(abs(u-v) for u,v in zip(x,y))>=spacing
               for x,y in combinations(retained,2))
    checks+=1
out["thinnings"]=checks

# Every pair of allowed switch positions has a common suffix/prefix.
checks=0
for L in range(4,110):
    for J,T in product(range(1,9),repeat=2):
        for l,r in combinations(range(L,2*L+1,T+J),2):
            start=T+l+T
            end=T+r
            assert T<=start<end<=start+2*L and end-start>=J
            assert r-l-T==end-start
            checks+=1
out["switch_pairs"]=checks

checks=0
for n in range(1,18):
    for labels in product([0,1],repeat=n):
        if 2*sum(labels)<n:
            continue
        score=sum(-15 if x else 10 for x in labels)
        assert 2*score<=-5*n
        assert score+n*log(2)<=-n
        checks+=1
out["marked_words"]=checks

# Joint names sampled relatively independently given a finite factor.
# This checks conditional entropy additivity and the unconditioned bound.
def entropy(prob):
    return -sum(float(p)*log(float(p)) for p in prob if p)

checks=0
for rep in range(600):
    n=rng.randrange(2,7)
    weights=[rng.randint(1,14) for i in range(rng.randrange(2,6))]
    fac=[F(i,sum(weights)) for i in weights]
    names=[]
    for w in fac:
        rel=[rng.randrange(10) for i in range(n)]
        rel[0]+=1
        names.append([F(i,sum(rel)) for i in rel])
    H=sum(float(w)*entropy(row) for w,row in zip(fac,names))
    H2=sum(float(w)*entropy([a*b for a,b in product(row,repeat=2)])
           for w,row in zip(fac,names))
    assert abs(H2-2*H)<1e-10
    law=[sum(w*row[a]*row[b] for w,row in zip(fac,names)) for a,b in product(range(n),repeat=2)]
    assert sum(law)==1 and entropy(law)+1e-10>=H2
    checks+=1
out["relative_joinings"]=checks
# A negative control. Different transition times admit the same binary
# record under complete-piece tests. An overlapping prefix detects it.
ambiguous=0
for L in range(60,200):
    for T in range(1,8):
        for gap in range(1,L//10):
            l=L
            r=l+T+gap
            seq=[0]*(T+r)+[1]*(T+2*L)
            first=lambda u: seq[T:T+u]
            second=lambda u: seq[2*T+u:2*T+u+2*L]
            assert all(sum(first(u))==0 and 10*sum(second(u))>18*L
                       for u in (l,r))
            assert sum(second(l)[:gap])==0
            ambiguous+=1
out["ambiguous_whole_piece_tests"]=ambiguous

result=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(result,encoding='utf-8')
print(result,end='')
