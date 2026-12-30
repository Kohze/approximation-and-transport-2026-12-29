"""Finite checks for Slow divergence and thin slabs. Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations as choose, product
from math import gcd, prod, comb
from random import Random
import argparse
import json


def all_wedges(m,k):
    # Compute every maximal-positive projection as a polynomial matrix.
    # Columns are input basis wedges. Every column must have its own
    # nonzero row/monomial coordinate visible in no other column.
    N=m+k
    terms=0
    wedges=0
    for r in range(N+1):
        keys={}
        for inp in choose(range(N),r):
            free=[i for i in inp if i>=m]
            used=set(inp)-set(free)
            def visit(j,out,monomial):
                nonlocal terms
                if j==len(free):
                    if sum(i<m for i in out)!=min(r,m):
                        return
                    key=(tuple(sorted(out)),tuple(sorted(monomial)))
                    assert key not in keys
                    keys[key]=inp
                    terms+=1
                    return
                u=free[j]
                if r>m:
                    visit(j+1,out|{u},monomial)
                for i in range(m):
                    if i not in out:
                        visit(j+1,out|{i},monomial+[(i,u)])
            visit(0,used,[])
        assert len(set(keys.values()))==comb(N,r)
        wedges+=comb(N,r)
    return terms,wedges


def pair_coefficients(n):
    # Two special inputs 0,1. Remaining columns are the positive axis
    # (2) and the free negative axes. Rows use the transformed negative basis.
    detected=0
    for r in range(1,n+1):
        keys={}
        for w in choose(range(n+1),r):
            for j in w:
                if j<2 or (2 in w and j!=2):
                    continue
                tag=(j,tuple(i for i in w if i!=j))
                assert tag not in keys
                keys[tag]=w
        assert set(keys.values())=={w for w in choose(range(n+1),r) if max(w)>=2}
        detected+=len(keys)
    return detected


def solve(rng,n):
    b=sorted((rng.randint(1,9) for _ in range(n)),reverse=True)
    R=[2**i for i in b]
    E=prod(R)
    assert E//R[0]>=R[-1]
    if n==2:
        assert E==R[0]*R[-1]
    q=[F(rng.randint(-10,10),10) for _ in b]
    q[0]=F(rng.randint(10,50),10)
    q[-1]=F(rng.randint(10,11),10)
    Q=[F(rng.randint(-10,10),10)*v for v in R]
    Q[-1]=R[-1]
    Q[0]=max([R[0],5*R[0]],key=lambda t:abs(q[-1]*t-q[0]*Q[-1]))
    p=F(rng.randint(-10,10),10)
    P=rng.randint(-R[0],R[0])
    Y=[F(rng.randint(-10,10),10) for _ in b]
    Y[0]=Y[-1]=0
    z,w=rng.choice([-1,1]),rng.choice([-1,1])
    h=2**rng.randint(1,10)
    dot=lambda a,x:sum(ai*xi for ai,xi in zip(a,x))
    v=F(z,E*h)-p-dot(Y,q)
    u=F(w,E)-P-dot(Y,Q)
    D=q[0]*Q[-1]-q[-1]*Q[0]
    assert abs(D)>=2*R[0]
    Y[0]=(v*Q[-1]-u*q[-1])/D
    Y[-1]=(u*q[0]-v*Q[0])/D
    assert E*(p+dot(Y,q))==F(z,h)
    assert E*(P+dot(Y,Q))==w
    assert max(map(abs,Y))<=10*n


def primitive(Q):
    # Standard lattice with v=(0,1,0,...,1).
    # Compare quotient primitivity with gcd of all rank-two minors.
    count=0
    good=0
    for w in product(*Q):
        g=gcd(w[0],w[1]-w[-1],*w[2:-1])
        v=[0,1]+[0]*(len(w)-3)+[1]
        assert g==gcd(*(v[i]*w[j]-v[j]*w[i] for i,j in choose(range(len(w)),2)))
        assert w[1]-w[-1]>0
        count+=1
        good+=int(g==1)
    assert good*3>count
    return count,good


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=30000)
    args=parser.parse_args()
    rng=Random(61937)
    a=[all_wedges(m,k) for m in range(1,10) for k in range(10-m)]
    b=sum(pair_coefficients(n) for n in range(2,14))
    for _ in range(args.trials):
        solve(rng,rng.randint(2,9))
    samples=[]
    for widths in [(40,20),(64,10),(15,12,10),(12,7,5,4),(8,5,4,4,3)]:
        x,*mid,y=widths
        samples.append(primitive([range(-x,x+1),range(4*x,5*x+1),
            *[range(-a,a+1) for a in mid],range(y,11*y//10+1)]))
    print(json.dumps(dict(polynomial_terms=sum(t for t,_ in a),
        basis_wedges=sum(w for _,w in a), pair_terms=b,
        substitutions=args.trials, projected_pairs=sum(z for z,_ in samples),
        primitive_pairs=sum(z for _,z in samples)),indent=2))


if __name__=='__main__':
    main()
