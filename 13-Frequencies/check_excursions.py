"""Exact periodic tests of the depth-law and replenishment formulas."""
from fractions import Fraction as F
from random import Random
from math import log,log1p,fsum
import argparse


def integral(d,word):
    # Compute piece times directly from the coordinates.
    height=F(1)
    total=F()
    pieces=[]
    for r,c in word:
        start=d*height
        middle=(d-1+r)*height
        end=d*r*height
        nextstart=c*end
        total+=nextstart-middle
        pieces.append((start,middle,end,nextstart))
        height*=c*r
    w=total/(d*(height-1))
    w0=w
    ans=F(1)
    starts=[]
    for a,b,e,t in pieces:
        starts.append(d*w-(d-1))
        ans=min(ans,a*w/b)
        w=(a*w+t-b)/t
    assert w0==w
    return starts,ans


def check(rng):
    d=rng.randint(2,15)
    word=[(F(rng.randint(11,110),10),F(rng.randint(10,55),10))
          for _ in range(rng.randint(1,12))]
    starts,h=integral(d,word)
    ratios=[]
    costs=F(1)
    budget=F(1)
    err=0
    for i,(r,c) in enumerate(word):
        z=starts[i]
        assert 0<=z<1 and starts[(i+1)%len(word)]==1-(1-z/r)/c
        low=max(0,h*(d-1+r)-(d-1))
        assert z>=low
        costs*=(1-low/r)/(1-low)
        budget*=c
        ratios.append((1-z/r)/(1-z))
        # Check the time spent below a threshold of ratio u in the
        # outgoing and returning arcs via the exact sum parameters.
        u=1+(r-1)*F(rng.randint(0,100),100)
        outward=(d-1+u)/d
        inward=d*r/(r+(d-1)*r/u)
        assert outward*inward==u
        err=max(err,abs(log(float(outward))+log(float(inward))-log(float(u))))
    prod=F(1)
    for t in ratios: prod*=t
    assert prod==budget and costs<=budget
    assert min((d-1+z)/(d-1+r) for z,(r,c) in zip(starts,word))==h
    return err,len(word),int(costs==budget)


def single(d,r,c):
    starts,h=integral(d,[(r,c)])
    p=log(float(c))/log(float(c*r))
    z=(1-1/c)/(1-1/(r*c))
    assert starts==[z] and (d-1+z)/(d-1+r)==h
    return p,h*(d-1)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=20000)
    args=cli.parse_args()
    rng=Random(918220)
    results=[check(rng) for _ in range(args.cases)]
    print("periods",args.cases,"excursions",sum(n for _,n,_ in results),
          "tight budgets",sum(t for _,_,t in results))
    print("max numerical log discrepancy",max(e for e,_,_ in results))
    for c in [F(1),F(4,3),F(3),F(10),F(100)]:
        print("r=3 c",c,"p and dimension",*single(2,F(3),c))
