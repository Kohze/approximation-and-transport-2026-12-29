"""Independent finite-state dynamic programming for the response formula.
Standard library. Run alongside entropy_check.py with assertions enabled.
Tests the optimization of the surrogate functional, never the dimension.
"""
from functools import lru_cache
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import isqrt, comb
from entropy_check import L,scale
from pathlib import Path
from collections import Counter
import json
assert __debug__
P=10**30

@lru_cache(maxsize=None)
def weight(x,j):
    # Return w such that w/P <= psi(x) <= (w+2)/P.
    if not x:return 0
    a,b=abs(x.numerator),x.denominator
    if not j:
        # x log |x|
        v=L(a)-L(b)
        lo,hi=a*(v-32),a*(v+32)
        denom=b*scale
    else:
        # psi_{1-1/2^j}(x) for dyadic deficits, applied to |x|.
        lo=a*scale//b
        hi=(a*scale+b-1)//b
        for _ in range(j):
            lo=isqrt(lo*scale)
            hi=1+isqrt(hi*scale-1)
        assert lo>0 and hi>=lo
        # (|x|-|x|/root)*2^j. Use common denominator.
        denom=b*lo*hi
        lo,hi=(a*(lo-scale)*hi)<<j,(a*(hi-scale)*lo)<<j
    if x<0:lo,hi=-hi,-lo
    q=lo*P//denom
    assert q*denom<=lo*P<=hi*P<=(q+2)*denom
    return q

def formula(n,r,j):
    b=r+1
    w=weight(b,j)
    values=[k*w+(n-k)*weight(r-F(k,n-k),j) for k in range(n//2+1)]
    values.append(n//2*(w+weight(r-1,j))+(n%2)*weight(r,j))
    return max(values),values.index(max(values))

def direct(Lm,nmax,r,j):
    # No structure assumption on an optimizing distribution.
    # State is the integer sum of the signed deviations so far.
    w=[weight(r+F(i,Lm),j) for i in range(-Lm,Lm+1)]
    last=[0]
    for n in range(1,nmax+1):
        m=Lm*min(n,nmax-n)
        t=(len(last)-1)//2
        nxt=[]
        for x in range(-m,m+1):
            u,v=max(0,x+Lm-t),min(2*Lm,x+Lm+t)
            z=x+Lm+t
            nxt.append(max(w[k]+last[z-k] for k in range(u,v+1)))
        yield n,nxt[m]
        last=nxt

def grid(Lm,nmax,offsets,js,exact):
    out=Counter()
    for j in js:
        for i in offsets:
            r=F(i,Lm)
            for n,v in direct(Lm,nmax,r,j):
                g,k=formula(n,r,j)
                # Compare two optima bracketed to within 2*n/P.
                assert v<=g+2*n,(j,r,n,v,g)
                out['grid_tests']+=1
                if exact:
                    assert all(Lm*a%(n-a)==0 for a in range(n//2+1))
                    assert g<=v+2*n,(j,r,n,v,g)
                    out['two_sided']+=1
                elif v+2*n<g:out['coarsening_strict']+=1
                if k==n//2+1:out['balanced_used']+=1
                if n==3 and not r:
                    # k=1 gives {1,-1/2,-1/2}.
                    assert abs(g-2*weight(F(-1,2),j))<=2*n
                if n==2 and r<=0:assert g<=2*weight(r,j)+4
    return dict(out)

def convergence():
    # Separate high precision check of the asymptotic boundary correction.
    rows=[]
    with localcontext() as c:
        c.prec=82
        def bisect(f):
            a,b=D('0.01'),D(1)
            assert f(a)<0<f(b)
            for t in range(235):
                m=(a+b)/2
                if f(m)>0:b=m
                else:a=m
            return (a+b)/2
        u=bisect(lambda v:v.ln()+1+v)
        r=u/(1+u)
        for k in [1,2,4,8,12,16,20,24,28,32,40,52]:
            e=D(2)**(-k)
            v=bisect(lambda t:t**e+e*t-(1-e))
            assert 0<v<u
            b=v/(1+v)
            # Peak from the two-point distribution.
            assert abs((v**(1-e)-v)/e/(1+v)-v**(1-e))<D('1e-48')
            ratio=(r-b)/(r*e)
            assert abs(ratio-D('0.5'))<e
            rows.append({'log2_denominator':k,'width':str(+b)[:35],
                         'relative_first_correction':str(ratio)[:35]})
        return {'limiting_width':str(r)[:35],'examples':rows}

if __name__=='__main__':
    out={}
    out['boundary']=convergence()
    out['all_candidates_on_grid']=grid(60,7,range(-90,91),[0,1,2,4,6,10],True)
    print(out['all_candidates_on_grid'],flush=True)
    out['larger_cardinalities']=grid(20,36,range(-30,31,2),[0,2,4,12],False)
    print(out['larger_cardinalities'],flush=True)
    Path('offset-check.json').write_bytes((json.dumps(out,indent=2)+'\n').encode())
