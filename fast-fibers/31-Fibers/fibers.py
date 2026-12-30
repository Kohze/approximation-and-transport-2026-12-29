"""Integer tests for the two-row counting argument."""
import argparse
from itertools import combinations as choose
from random import Random
import json


def axis_wedges(n):
    # Work in an orthonormal negative basis with the last direction
    # parallel to q. Input with an extra y coordinate has variation
    # r_0 wedge eta as r_0 runs through the first n-1 axes.
    checks=0
    for degree in range(1,n):
        out=set()
        found=set()
        for eta in choose(range(n),degree-1):
            for j in range(n-1):
                if j not in eta:
                    key=(j,tuple(sorted(eta+(j,))))
                    assert key not in out
                    out.add(key)
                    found.add(eta)
                    checks+=1
        assert found==set(choose(range(n),degree-1))
    # At degree n at least one such coefficient need not be seen.
    eta=tuple(range(n-1))
    assert all(j in eta for j in range(n-1))
    return checks


def trial(rng,n,edge):
    # All exponents expressed in units 1/H, H common denominator.
    # Take the auxiliary height with denominator H**2.
    if edge:
        raw=[rng.randint(1,14) for _ in range(n)]
        raw[0]=min(raw[0],sum(raw[1:]))
        raw.sort(reverse=True)
        if 2*raw[0]>sum(raw):
            raw[0]=sum(raw[1:])
        H=2*sum(raw)
        B=[2*x for x in raw]
        a=B[0]
    else:
        raw=sorted([rng.randint(1,1000) for _ in range(n)],reverse=True)
        H=3*sum(raw)
        B=[3*x for x in raw]
        a=rng.randint(2,min(H//2,B[0]))
    b=B[0]
    A=H-a
    eps=rng.randint(1,a-1)
    h=a-eps
    z=[h*x for x in B]
    u=z[0]
    # R_L
    diag=[-h*H-u,u]+z
    assert sum(diag)==0 and max(diag)==u
    assert A*H-u>0 and a*H-u>0
    assert max(diag[0]+x for x in diag[1:])==-h*H
    assert max(diag[1:])+max(diag[2:])==2*u
    assert 2*u<=b*H
    assert sum(diag[:2])+a*H==eps*H>0
    # Degree n dual exponent is the sum of omitted entries of R_L.
    pairs=0
    for i,j in choose(range(n+2),2):
        pairs+=1
        if i==0:
            assert diag[i]+diag[j]<=-h*H
        else:
            assert diag[i]+diag[j]<=2*u
    # All-positive projections with omitted contracting rows.
    assert all(H*r-t>0 for r,t in zip(B,z))
    for k in range(1,n):
        assert sum(diag[:2])+H*H+sum(sorted(t-H*r for r,t in zip(B,z))[:k])>0
    # Fiber and grid exponents before and after cancellation.
    M=A+b
    D=n+2
    r=rng.randint(10000,30000)
    T=M*r
    S=(a+B[-1])*r
    R=S*M
    assert b-a==M-H>=0
    assert (b-a)-M==-H
    cost=-(D-1)*H*T+(D*H-M)*T-(2*n-1)*R+(b-a)*(T-S)
    assert cost==-2*n*R+H*S
    if edge:
        assert M==H and cost==-(2*n-1)*R
    return pairs


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=80000)
    args=parser.parse_args()
    rng=Random(471777)
    wedge=sum(axis_wedges(n) for n in range(2,15))
    pairs=sum(trial(rng,rng.randint(2,18),i%4==0) for i in range(args.trials))
    print(json.dumps(dict(trials=args.trials,zero_branching=(args.trials+3)//4,
        dual_pairs=pairs,projection_terms=wedge),indent=2))
