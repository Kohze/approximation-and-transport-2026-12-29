"""Two independent evaluations of the exact quantile-pair formula.
One integrates the quantile of the sorted shifted mixture. The other
computes the pair probabilities by rectangles in quantile coordinates.
"""
import numpy as np
from scipy.special import ndtri
import argparse

def I(x):
    return np.exp(-.5*ndtri(np.clip(x,0.,1.))**2)/np.sqrt(2*np.pi)

def bounds(w):
    b=np.cumsum(w)
    b[-1]=1.
    return np.r_[0.,b[:-1]],b

def cost(x,w):
    i=np.argsort(x)
    a,b=bounds(w[i])
    return np.sum(x*x*w)+1-2*np.sum(x[i]*(I(a)-I(b)))

def direct(x,w,p,h):
    y=np.r_[x+h*p,x-h*(1-p)]
    r=np.r_[(1-p)*w,p*w]
    return (cost(x,w)-cost(y,r)+p*(1-p)*h*h)/(2*I(p))

def pairs(x,w,p,h):
    a,b=bounds(w)
    def J(u,v): return I((1-p)*u+p*v)
    # Off-diagonal rectangles have mixed derivative -p(1-p)/I.
    W=np.triu(J(a[:,None],b)+J(b[:,None],a)-J(a[:,None],a)-J(b[:,None],b),1)
    np.fill_diagonal(W,J(a,b)-(1-p)*I(a)-p*I(b))
    W/=I(p)
    if abs(W.sum()-1)>1e-10 or W.min()<-1e-11: raise ArithmeticError(W)
    return np.sum(np.maximum(h+x[:,None]-x,0)*W)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=3000)
    cli.add_argument("--seed",type=int,default=12082)
    args=cli.parse_args()
    print(vars(args))
    rng=np.random.default_rng(args.seed)
    worst=0.
    for i in range(args.cases):
        n=rng.integers(1,21)
        x=np.sort(rng.normal(size=n))
        w=rng.uniform(.1,2.,n)
        w/=w.sum()
        p=rng.uniform(.01,.99)
        h=rng.uniform(0,4)
        a=direct(x,w,p,h)
        b=pairs(x,w,p,h)
        worst=max(abs(a-b),worst)
        if abs(a-b)>1e-10: raise ArithmeticError((x,a,b))
    print("All checks passed. Largest absolute discrepancy",worst)
