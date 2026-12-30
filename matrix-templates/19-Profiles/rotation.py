"""Direct checks of the rank-independent minimal contraction cycle.
Unit-height steps. At a finite resolution we integrate exactly by
splitting at the physical gap crossing times, without the score formula.
"""
from argparse import ArgumentParser
from math import gcd
from collections import Counter
from itertools import accumulate

def steps(k,p):
    x=[0]*k
    for j in range(k//gcd(k,p)):
        a,b=divmod(j*p,k)
        l=k-b
        assert x==[a]*l+[a+1]*b
        v=[0]*max(l-p,0)+[1]*min(l,p)+[0]*min(b,k-p)+[1]*max(p-l,0)
        y=[u+w for u,w in zip(x,v)]
        yield x,y,v
        x=y
    assert x==[p//gcd(k,p)]*k

def score(x,y,v,u,z):
    # Evaluate at t=u/z. Threshold is given separately via gap comparison.
    return [a*(z-u)+b*u for a,b in zip(x,y)]

def value(row,v,threshold):
    p=s=b=0
    d=0
    for i,(a,w) in enumerate(zip(row,v)):
        if i and a-row[i-1]>threshold:
            p+=s
            d+=p*(b-s)
            s=b=0
        b+=1
        s+=w
    return d+(p+s)*(b-s)

def check(k,p,z,c):
    last=[0]*k
    n=0
    exact=[0]*(z+1)
    for x,y,v in steps(k,p):
        slopes=list(accumulate(v))
        assert slopes[-1]==p
        for i in range(1,k):
            if x[i]>x[i-1]:
                assert last[i-1]<=slopes[i-1]==min(i,p)
            assert x[i]>=x[i-1] and y[i]>=y[i-1]
            if x[i]==x[i-1] and y[i]==y[i-1]:
                assert v[i]==v[i-1]
        last=slopes
        n+=1
        for b in range(z):
            row=score(x,y,v,2*b+1,2*z)
            for a in range(z+1):
                val=value(row,v,2*a)
                exact[a]+=val
                c["readings"]+=1
        c["steps"]+=1
    for a,h in enumerate(exact):
        assert 2*h==n*p*(k-p)*(z+a),(k,p,z,a,h)
    c["shapes"]+=1

if __name__=="__main__":
    opt=ArgumentParser()
    opt.add_argument("--max-k",type=int,default=20)
    opt.add_argument("--den",type=int,default=6)
    args=opt.parse_args()
    assert __debug__ and args.den>=1 and args.max_k>=2
    c=Counter()
    for k in range(2,args.max_k+1):
        for p in range(1,k):
            check(k,p,args.den,c)
        print(k,dict(c),flush=True)
    print("All rotation cycles passed.",args)
