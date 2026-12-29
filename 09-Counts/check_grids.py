"""Exact integer checks for the prime-grid lift and determinant identities.
Reduced and unreduced rational inputs serve only as finite test cases.
Run with standard Python.
"""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from random import Random
import argparse

def nearest(b,y):
    # Return (nearest integer, absolute numerator of error).
    r=b%y
    return (b//y,r) if 2*r<=y else (b//y+1,y-r)

def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0: n//=p
        p+=1
    if n>1: yield n

def check_length(rng):
    # Q=2^n, P arbitrary smooth <=Q. E=2^-k, V=Q E/P>1.
    n=rng.randint(3,14)
    Q=2**n
    k=rng.randrange(0,n)
    P=1
    for _ in range(rng.randrange(n+1)):
        p=rng.choice([2,3,5,7,11])
        if P*p*2**k<Q: P*=p
    den=rng.randrange(10**7,10**11)
    x=rng.randrange(-den,2*den)
    # Multiply all lengths by den*2^k*P. Bound r by sqrt(R/E).
    maxr=isqrt(Q*2**k//P)
    def val(r):
        j,e=nearest(P*r*x,den)
        return max(P*r*den,Q*2**k*e)
    best=min(Q*2**k*den,*[val(r) for r in range(1,maxr+1)])
    lift=Q*2**k*den
    for q in range(1,P*maxr+1):
        a,b=nearest(q*x,den)
        g=gcd(q,P)
        # Scaled lift length: max(E*q/g,Q*error/g).
        # A non-nearest numerator may reduce the fraction, so include
        # all q here. A further reduction can only shorten the lift.
        e=max(P*q*den,Q*2**k*P*b)//g
        lift=min(lift,e)
    if lift!=best: raise AssertionError((n,k,P,x,den,best,lift))
    return maxr,P*maxr

def check_score(rng):
    # Overlap of finitely many prime shares. All arithmetic here is rational.
    c=[F(rng.randrange(20)) for _ in range(5)]
    c=[z/max(1,sum(c)) for z in c]
    d=[F(rng.randrange(20)) for _ in c]
    d=[z/(sum(d)+rng.randrange(1,60)) for z in d]
    h=F(rng.randrange(60),rng.randrange(1,20))
    r=1/(1+h)
    l=1-(2-sum(c))*r
    H=l-sum(abs(a*r-b) for a,b in zip(c,d))
    def score(t):
        return min(1-2*t,2*h*t-1)-sum(d)+2*sum(min(t*a,b) for a,b in zip(c,d))
    assert score(r)==H
    vertices=[F(0),F(1),r,F(rng.randrange(200),37)]
    vertices.extend(b/a for a,b in zip(c,d) if a>0)
    for t in vertices:
        assert 0<=H-score(t)<=2*(1+h)*abs(t-r)
    return len(vertices)

def check_lines(rng):
    # Compare residue-restricted counts on a single determinant line
    # to the predicted density over a complete period m*|l|.
    m=rng.randint(1,16)
    l=rng.choice([-1,1])*rng.randint(1,32)
    a,b,c,d=1,0,0,1
    for _ in range(6):
        k=rng.randint(-6,6)
        a,b,c,d=-c,-d,a+k*c,b+k*d
    assert a*d-b*c==1
    freq={}
    for k in range(m*abs(l)):
        x=a*k+c*l
        y=b*k+d*l
        if gcd(x,y)==1:
            uv=(x%m,y%m)
            freq[uv]=freq.get(uv,0)+1
    predicted=abs(l)*prod(F(p-1,p) for p in primes(abs(l)) if m%p)
    assert int(predicted)==predicted
    for u in range(m):
        for v in range(m):
            ok=(a*v-b*u-l)%m==0 and gcd(u,v,m)==1
            assert freq.get((u,v),0)==(int(predicted) if ok else 0)
    return m*m

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--seed",type=int,default=403991)
    cli.add_argument("--cases",type=int,default=10000)
    args=cli.parse_args()
    print(vars(args))
    rng=Random(args.seed)
    z=[0,0,0,0]
    for _ in range(args.cases):
        a,b=check_length(rng)
        z[0]+=a; z[1]+=b
        z[2]+=check_score(rng)
        z[3]+=check_lines(rng)
    print("All checks passed.")
    print("Direct grid denominators, lifted denominators, score comparisons, residue classes")
    print(*z)
