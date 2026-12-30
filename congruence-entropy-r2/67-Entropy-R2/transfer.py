"""Finite diagnostics for the overlap and spectral comparisons.
Python 3.11 and NumPy 1.26. This is floating point evidence only.
"""
from pathlib import Path
import argparse
import itertools
import math
import json
import numpy as np


def factors(p, a, s):
    if a==0:
        return p**(-s*(p-1)/(p+1))
    return ((p**a+p**(1-a))/(p+1))**(s/a)


def product(f):
    m=np.ones((1,1))
    for t in f:
        m=np.kron(m, np.array([[1.,t],[t,1.]]))
    return m


def squarefree(a,s):
    t=[factors(p,a,s) for p in (2,3,5,7)]
    full=product(t)
    mid=product(t[1:3])
    out=product([t[0],t[3]])
    op=np.linalg.eigvalsh(out)[-1]
    mids=np.zeros((4,2))
    for n in range(1,5):
        for ii in itertools.combinations(range(4),n):
            v=mid[np.ix_(ii,ii)]
            mids[n-1]=np.maximum(mids[n-1],[np.linalg.eigvalsh(v)[-1],v.sum()/n])
    mx=0.
    count=0
    for n in range(1,17):
        bound=op*mids[:min(4,n)].max(axis=0)
        for ii in itertools.combinations(range(16),n):
            v=full[np.ix_(ii,ii)]
            ratios=np.array([np.linalg.eigvalsh(v)[-1],v.sum()/n])/bound
            mx=max(mx,float(ratios.max()))
            assert (ratios <= 1+1e-11).all()
            count+=1
    return dict(a=a,s=s,cases=count,maximum_ratio=mx)


def summed_changes(X,s,primes):
    # Compare three local functions at the two endpoint weights.
    def profiles(v):
        lo,hi=np.zeros_like(v),np.full_like(v,80.)
        for _ in range(64):
            x=(lo+hi)/2
            mask=x/np.sinh(x)>v
            lo,hi=np.where(mask,x,lo),np.where(mask,hi,x)
        x=np.where(v>=1,0.,(lo+hi)/2)
        u=1/(1+np.exp(2*x))
        H=-u*np.log(u)-(1-u)*np.log1p(-u)
        d=x**3/np.where(x==0,1.,np.sinh(2*x))
        return np.array([H,d,v*(1/np.cosh(x)-1)-H])
    y=X**(-s)
    target=profiles((X/primes)**s)
    rows=[]
    for a,c in ((0,1.),(.5,4**s)):
        t=factors(primes,a,s)
        z=profiles(np.arctanh(t)/(c*y))
        sums=np.abs(target-z).sum(axis=1)
        assert np.isfinite(sums).all() and max(sums)<50
        rows.append(dict(X=X,a=a,s=s,entropy=float(sums[0]),gradient=float(sums[1]),
                         shifted_pressure=float(sums[2])))
    return rows

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--out",type=Path)
    opt=cli.parse_args()
    yes=np.ones(250001,dtype=bool)
    yes[:2]=False
    for i in range(2,501):
        if yes[i]:yes[i*i::i]=False
    primes=np.where(yes)[0].astype(float)
    arr=[squarefree(a,.75) for a in [0,.25,.5]]
    data=dict(cubes=arr,prime_limit=250000,prime_count=len(primes),
              changes=[r for X in (50,200,800,3200,12800)
                       for r in summed_changes(X,.75,primes)])
    s=json.dumps(data,indent=2)+'\n'
    print(s)
    if opt.out:
        opt.out.write_text(s,encoding="utf-8")
