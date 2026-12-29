"""Rigorous bounds for finite mixtures with rational weights and height ratios.

Use the atom key 1 for diagonal mass. A key r>1 means U_[0,log r].
All inputs are exact rationals or strings. Logs are bounded by a positive
power series after reduction to [1,2], with an explicit geometric tail.
"""
from fractions import Fraction as F
from functools import lru_cache


@lru_cache(maxsize=20000)
def log_bounds(x,n):
    x=F(x)
    assert x>=1 and n>0
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**e: e-=1
    t=x / 2**e
    assert 1<=t<2
    def series(v):
        z=(v-1)/(v+1)
        s=F(0)
        power=z
        for k in range(n):
            s+=2*power/(2*k+1)
            power*=z*z
        return s,s+2*power/((2*n+1)*(1-z*z))
    a,b=series(F(2))
    l,u=series(t)
    return e*a+l,e*b+u


def bound(d,cap,laws,bits=30):
    """Enclose Hausdorff dimension for finitely many constraints.

    For multiple laws the prescribed cluster set is their convex hull.
    cap is exp(Lambda). The returned width is at most (d-1)*2**(-bits).
    """
    cap=F(cap)
    laws=[[(F(k),F(v)) for k,v in row.items()] for row in laws]
    assert d>=2 and cap>=1 and bits>0 and laws
    for row in laws:
        assert all(1<=k<=cap and v>=0 for k,v in row)
        assert sum(v for k,v in row)==1
    def test(h,n):
        pending=False
        for row in laws:
            a=b=F()
            for r,w in row:
                if not w: continue
                if r==1:
                    a-=w
                    b-=w
                    continue
                z=h*(d-1+r)-(d-1)
                if z<=0: continue
                if z>=1: return False
                l,u=log_bounds((1-z/r)/(1-z),n)
                ll,uu=log_bounds(r,n)
                a+=w*l/uu
                b+=w*u/ll
            if a>0: return False
            if b>0: pending=True
        return None if pending else True

    lo,hi=F(0),F(d)/(d-1+cap)
    if test(hi,12) is True:
        return hi*(d-1),hi*(d-1)
    while hi-lo>F(1,2**bits):
        # The zero-cost part is recognized exactly. Above it a positive
        # active contribution is strictly increasing, so at most one of
        # the two probes is undecidable by successively tighter bounds.
        n=8
        while True:
            x=(2*lo+hi)/3
            y=(lo+2*hi)/3
            a,b=test(x,n),test(y,n)
            if a is not None or b is not None: break
            n*=2
        if a is True: lo=x
        if b is True: lo=y
        if b is False: hi=y
        if a is False: hi=x
    return lo*(d-1),hi*(d-1)


if __name__=="__main__":
    for d,cap,laws,exact in [
        (2,3,[{3:1}],F(1,4)),
        (2,3,[{1:"1/2",3:"1/2"}],F(7,16)),
        (2,3,[{1:1}],F(1,2)),
        (2,5,[{1:"1/2",3:"1/2"}],F(1,3)),
        (2,3,[{1:"1/2",3:"1/2"},{3:1}],F(1,4)),
        (2,4,[{1:'1/4',3:'3/8',4:'3/8'}],None),
        (4,5,[{1:"1/3",2:"1/3",5:"1/3"}],None),
    ]:
        l,u=bound(d,cap,laws,40)
        assert u-l<=F(d-1,2**40)
        if exact is not None: assert l<=exact<=u
        print("d",d,"ratio cap",cap,"laws",laws)
        print("closed interval",l,u,"midpoint about",float((l+u)/2))
