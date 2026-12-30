"""Finite evidence for the weighted matrix escape estimates."""
import argparse
from fractions import Fraction as F
import json
from math import log, prod
from random import Random


def det(rows):
    # Fraction-free elimination with row interchanges.
    n=len(rows)
    a=[list(r) for r in rows]
    prev=sign=1
    for i in range(n):
        j=next((k for k in range(i,n) if a[k][i]),None)
        if j is None:
            return 0
        if j!=i:
            a[i],a[j]=a[j],a[i]
            sign=-sign
        pivot=a[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                num=a[j][k]*pivot-a[i][k]*a[j][i]
                assert num%prev==0
                a[j][k]=num//prev
        prev=pivot
    return sign*prev


def gram(vs):
    return det([[sum(x*y for x,y in zip(a,b)) for b in vs] for a in vs])


def covolume(rng,m,n):
    d=m+n
    j=rng.randint(1,min(m,n))
    v=[[int(i==k) for i in range(d)] for k in range(d)]
    for _ in range(7*d):
        a,b=rng.sample(range(d),2)
        r=rng.choice((-2,-1,1,2))
        v[a]=[x+r*y for x,y in zip(v[a],v[b])]
    assert abs(det(v))==1
    both=v[:m-j]
    V=v[:m]
    W=both+v[m:m+j]
    union=v[:m+j]
    assert gram(both)*gram(union)<=gram(V)*gram(W)
    assert (m-j)*n+(n-j)*m<2*m*n
    # Positive projection of the sheared frame.
    y=[[rng.randint(-2,2) for _ in range(n)] for _ in range(m)]
    w=[[u[i]+sum(a*b for a,b in zip(row,u[m:])) for i,row in enumerate(y)]
        +u[m:] for u in V]
    assert det([x[:m] for x in w])**2<=gram(w)
    # Product of truncated distances by Gram determinants.
    eps2=F(1,2**rng.randint(2,32))
    volumes=[gram(w[:i]) for i in range(m+1)]
    D=[F(volumes[i+1],volumes[i]) for i in range(m)]
    assert prod(D)==gram(w)
    assert prod(max(x,eps2) for x in D)<=max(gram(w),eps2)*prod(max(1,x) for x in D)


def primitive(x,delta):
    # Antiderivative for the truncated reciprocal.
    z=abs(x)
    v=z/delta if z<=delta else 1+log(z/delta)
    return v if x>=0 else -v


def row_integral(rng):
    # Normalize R=1. Condition on other entries in a row.
    n=rng.randint(1,40)
    p=rng.choice([-1,1])*10**rng.uniform(-8,8)
    shift=rng.uniform(-2,2)*n**0.5
    width=2*rng.uniform(n**(-0.5),1)
    t=rng.uniform(1,80)
    M=rng.uniform(0.01,2)
    delta=2.718281828459045**(-M*t)
    avg=(primitive(p+shift+width,delta)-primitive(p+shift-width,delta))/(2*width)
    assert avg>=0
    assert avg*max(1,abs(p))<=100*n*(1+t)


def cover(rng,m,n):
    a=[rng.randint(1,12) for _ in range(m)]
    b=[rng.randint(1,12) for _ in range(n)]
    A,B=sum(a),sum(b)
    speeds=[i*B+j*A for i in a for j in b]
    M=max(speeds)
    assert sum(speeds)==(m+n)*A*B
    loss=rng.randint(0,A*B)
    assert sum(speeds)-loss+sum(M-v for v in speeds)==m*n*M-loss
    for x,y in [(a,b),(b,a)]:
        cost=sum(F(i*sum(y),i*sum(y)+max(y)*sum(x)) for i in x)
        assert cost>=F(A*B,M)
        assert (cost==F(A*B,M))==(min(x)==max(x))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=20000)
    args=parser.parse_args()
    rng=Random(105177)
    for k in range(args.trials):
        m,n=rng.randint(1,5),rng.randint(1,5)
        covolume(rng,m,n)
        for _ in range(5):
            row_integral(rng)
            cover(rng,m,n)
    print(json.dumps(dict(integer_frames=args.trials,gram_tests=args.trials,
        conditioned_rows=5*args.trials,cover_tests=5*args.trials),indent=2))


if __name__=='__main__':
    main()
