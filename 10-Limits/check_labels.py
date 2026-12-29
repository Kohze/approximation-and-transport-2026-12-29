"""Arithmetic checks for residue reconstruction and single-prime Fourier grids.
The line codes are compared as sets of residue pairs, with no floating point.
"""
from math import gcd,isqrt,pi
from cmath import exp
import argparse,random

def primitive(m):
    return [(x,y) for x in range(m) for y in range(m) if gcd(x,y,m)==1]

def partner(x,y,m):
    # Solve x*v-y*u=1 mod m by extended Euclid.
    def eg(a,b):
        if b==0:return a,1,0
        d,h,k=eg(b,a%b)
        return d,k,h-(a//b)*k
    d,h,k=eg(x,y)
    g,r,_=eg(d,m)
    assert g==1
    return -k*r%m,h*r%m

def labels(m):
    seen=set()
    for x,y in primitive(m):
        u,v=partner(x,y,m)
        assert (x*v-y*u-1)%m==0
        code=tuple(sorted(((u+j*x)%m)*m+(v+j*y)%m for j in range(m)))
        if code in seen or len(set(code))!=m: raise ArithmeticError((x,y,m))
        seen.add(code)
    return len(seen)

def primes(n):
    return [p for p in range(2,n) if all(p%d for d in range(2,isqrt(p)+1))]

def fourier(rng,pr):
    p=rng.choice(pr)
    m=rng.randint(1,12)
    d=rng.randint(1,30)
    D=m*d
    b=rng.choice([s for s in range(D) if gcd(s,d)==1])
    k=rng.randrange(1,p**2) if rng.random()<.5 else p*rng.randrange(1,p)
    J=[b+D*j for j in range(p) if (b+D*j)%p]
    if len(J)!=p-1: raise ArithmeticError((p,m,d,b))
    # Work modulo D*p before evaluating each complex exponential.
    coeff=abs(sum(exp(-2j*pi*((k*j)%(D*p))/(D*p)) for j in J))/(p-1)
    target=1 if k%p==0 else 1/(p-1)
    return k%p==0,abs(coeff-target)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--limit",type=int,default=80)
    cli.add_argument("--trials",type=int,default=12000)
    cli.add_argument("--seed",type=int,default=112914)
    args=cli.parse_args()
    print(vars(args))
    print(sum(labels(m) for m in range(1,args.limit+1)),
          "different primitive labels tested across the moduli")
    rng=random.Random(args.seed)
    pr=[p for p in primes(1200) if p>360]
    records=[fourier(rng,pr) for _ in range(args.trials)]
    peak=max(v for _,v in records)
    if peak>1e-12: raise ArithmeticError(peak)
    print("Prime divides frequency in",sum(t for t,_ in records),"cases")
    print("Largest absolute coefficient error",peak)
