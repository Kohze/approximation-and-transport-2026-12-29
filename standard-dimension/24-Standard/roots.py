"""Exact finite checks for Standard-Dimension.tex.
No numerical lattice minima or dimension estimates are used.
"""
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from argparse import ArgumentParser

def direct(flag):
    # Definition 2.30 via the successive increments of nested sets.
    A=set()
    score=0
    for B in flag:
        new=set(B)
        assert not A&new
        A.update(new)
        score+=sum(max(0,x-y) for x in A for y in new)
    return score

def upper(weights,v):
    # Order positive roots by expansion speed.
    z=sorted(y-x for x,y in combinations(weights,2))
    t=F(v)
    for i,w in enumerate(z):
        if t<=w:return i+t/w
        t-=w
    raise AssertionError

def pair_test(r,d):
    weights=sorted(r.sample(range(-100,101),d))
    units=[]
    i=0
    score=F(0);count=F(0)
    while i<d:
        pair=i+1<d and r.randrange(3)
        if pair:
            k=r.randint(0,30)
            u=1-F(k,60)
            score+=u*(weights[i+1]-weights[i])
            count+=u
            units.append((weights[i:i+2],k))
            i+=2
        else:
            units.append(([weights[i]],0))
            i+=1
    # Forward and reverse parts and ties separated by all exact events.
    pts=sorted({0,60,*(x for b,k in units for x in [k,2*k])})
    observed=F(0)
    for a,b in zip(pts,pts[1:]):
        flag=[]
        for block,k in units:
            if a>=2*k:flag.append(block)
            elif a<k:flag.extend([[z] for z in block])
            else:flag.extend([[z] for z in reversed(block)])
        observed+=F(b-a,60)*direct(flag)
    assert score==observed
    assert upper(weights,score)>=count
    return len(pts)-1

def repeated_tests():
    v=(-2,-1,3)
    assert direct([[-2],[-1,3]])==4
    assert upper(v,4)==F(7,4)
    for d in range(3,101):
        small=list(range(d-1))
        S=sum(y-x for x,y in combinations(small,2))
        for R in (S+1,2*S,1000*S):
            w=small+[d-2+R]
            assert direct([[x] for x in w[:-2]]+[w[-2:]])==R
            assert upper(w,R)==(d-1)*(d-2)//2+1-F(S,R)
    for k in range(1001):
        v=F(1000+k,2000)
        t=1-v/2
        assert F(1,2)<=t<=1 and v+2*t==2 and v+t==1+v/2
    print("Counterexample, large-gap and equal-score formulas passed.")

def line_test():
    n=0
    for p,q,r,z in product(range(-6,7),repeat=4):
        if not p:continue
        x=-F(q,p);y=-F(z*q+r,p)
        assert x*p+q==0 and y*p+z*q+r==0
        # The first column of h inverse is the witness divided by p.
        assert (1,-x,x*z-y)==(1,F(q,p),F(r,p))
        n+=1
    print(n,"line identities passed.")

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--trials",type=int,default=800)
    cli.add_argument("--max-d",type=int,default=16)
    cli.add_argument("--seed",type=int,default=241973)
    args=cli.parse_args()
    assert __debug__
    repeated_tests()
    line_test()
    r=Random(args.seed)
    steps=sum(pair_test(r,r.randint(2,args.max_d)) for j in range(args.trials))
    print("All checks passed.",steps,"constant-direction intervals.",args)
