"""Finite allocation and schedule tests for the joint escape spectrum."""
from fractions import Fraction as F
from random import Random
from math import floor
import argparse
import json


def allocation(rng,m,n,k):
    a=sorted([rng.randint(1,8) for _ in range(m)],reverse=True)
    b=sorted([rng.randint(1,8) for _ in range(n)])
    A,B=sum(a),sum(b)
    H=A*B
    w=[[B*x+A*y for y in b] for x in a]
    speeds=sorted([(-w[i][j],i,-j) for i in range(m) for j in range(n)])
    p=rng.randint(0,H)
    index=rng.randint(1,m*n)
    if k%4==0:
        p=min(H,-sum(t[0] for t in speeds[:index]))
    if k%4==1:
        p=0
    z=[[0]*n for _ in a]
    remaining=p
    for v,i,j in speeds:
        z[i][-j]=min(-v,remaining)
        remaining-=z[i][-j]
        if remaining==0:
            s=-v
            break
    cols=sum(w,[])
    cost=sum(F(x,y) for x,y in zip(sum(z,[]),cols))
    gain=(m+n)*H-p+sum(max(0,s-x) for x in cols)
    assert F(gain,s)==m*n-cost
    assert sum(map(sum,z))==p
    # Compare every possible resolved group, including tied speed groups.
    e=0
    for t in set(cols):
        for i in range(m):
            indices=[j for j in range(n) if w[i][j]>=t]
            branch=max(0,sum(w[i][j] for j in indices)-sum(z[i]))
            assert branch==sum(w[i][j]-z[i][j] for j in indices)
            e+=1
    assert cost<=F(p,min(cols))
    return e,int(p==H),int(p==0)


def window(rng):
    # Finite ideal schedule with an exact cumulative mean check.
    j=rng.randint(8,50)
    x=2**rng.randint(55,120)
    W=x//j
    prior=F(rng.randrange(10001),10000)
    value=F(rng.randrange(10001),10000)
    end=(x*prior+W*value)/(x+W)
    assert (end-prior)*(x+W)==(value-prior)*W
    v=F(min(j-1,floor(j*value)),j)
    assert v<1 and 0<=value-v<=F(1,j)
    masses=[rng.randint(0,100) for _ in range(j)]
    masses[0]+=1
    total=sum(masses)
    elapsed=0
    active=0
    cap=x//j**4
    for k,u in enumerate(masses):
        L=min(cap,max(j**4,int(x**((k+0.5)/j))))
        count=(W*u)//(L*total)
        elapsed+=count*L
        active+=max(0,count-8)*L
    assert 0<=W-elapsed<=cap*j
    assert 0<=W-active<=9*cap*j
    assert abs(value*W-v*active)<=F(W,j)+9*cap*j
    return j


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=30000)
    args=parser.parse_args()
    rng=Random(601337)
    tests=full=empty=bins=0
    for k in range(args.trials):
        m,n=rng.randint(1,6),rng.randint(1,6)
        c,f,e=allocation(rng,m,max(2,n) if m==1 else n,k)
        tests+=c
        full+=f
        empty+=e
        bins+=window(rng)
    print(json.dumps(dict(trials=args.trials,branches=tests,full=full,
                          empty=empty,bins=bins),indent=2))
