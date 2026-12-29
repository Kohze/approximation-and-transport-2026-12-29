"""Rare downward shifts, using log-domain integration of the finite CDF.
The p=exp(-0.4 n) values need not be representable as machine floats.
Requires NumPy and SciPy.
"""
import numpy as np
from scipy.special import ndtri_exp,roots_laguerre,gammaln
from scipy.integrate import quad
import argparse

def fair(n,h,lam,degree):
    # Shift h*sqrt(n) is q spacings of 2/sqrt(n).
    q=round(h*n/2)
    if abs(q-h*n/2)>1e-8: raise ValueError("use a shift on the grid")
    i=np.arange(n+1,dtype=float)
    a=gammaln(n+1)-gammaln(i+1)-gammaln(n-i+1)-n*np.log(2)
    a-=np.logaddexp.reduce(a)
    F=np.r_[np.full(q,-np.inf),np.logaddexp.accumulate(a)[:-1],np.zeros(q)]
    u=F[:-q]
    v=F[q:]
    # Delta=F(x+h*sqrt(n))-F(x).
    delta=np.maximum(0,np.exp(v)-np.exp(u))
    keep=delta>0
    d=delta[keep]
    left=u[keep]
    logp=-lam*n
    # (I(u+p*Delta)-I(u))/p = Delta * E[-z(u+p*Delta*exp(-E))]
    # E exponential of mean 1. The far upper tail can be lost to roundoff.
    xs,ws=roots_laguerre(degree)
    total=0.
    for x,w in zip(xs,ws):
        logcdf=np.logaddexp(left,logp+np.log(d)-x)
        val=-ndtri_exp(np.minimum(logcdf,-1e-300))
        total+=w*np.sum(d*val)
    denom=np.sum(ws*(-ndtri_exp(logp-xs)))
    return 2*total/(n*denom)

def J(y):
    return ((1+y)*np.log1p(y)+(1-y)*np.log1p(-y))/2 if y<1 else np.inf

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--powers",type=int,nargs="+",default=[5,7,9,11,13,15,17])
    args=cli.parse_args()
    print(vars(args))
    print("h lambda n 24_nodes 64_nodes limit grid_change error")
    for h,lam in [(.625,.4),(1.25,1.)]:
        exact=quad(lambda y:min(1,np.sqrt(J(y)/lam)),0,h,points=[1] if h>1 else None,
                   epsabs=1e-13,epsrel=1e-13)[0]
        for k in args.powers:
            n=2**k
            a=fair(n,h,lam,24)
            b=fair(n,h,lam,64)
            print(h,lam,n,*["%.12g"%v for v in (a,b,exact,abs(a-b),abs(b-exact))],flush=True)
