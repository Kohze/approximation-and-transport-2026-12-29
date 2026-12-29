"""Direct characteristic-function quadrature for the one-noise example.
Floating point convergence check only. Requires numpy and scipy.
"""
import numpy as np
from scipy.special import ndtri,ndtr
from scipy.fft import dst,next_fast_len
from check_signs import math,sigma,rho,centers,weights,symmetric_cost,observed
import argparse

def B(t):
    x=np.abs(t)
    return np.maximum(1-x,0)**3*(1+3*x+x*x)

def finite_after(n,c,M,extra):
    # Evaluate survival by sine inversion on a grid with period 2M.
    N=next_fast_len(math.ceil(extra*M*n/(math.pi*c)))
    k=np.arange(1,math.ceil(M*n/(math.pi*c)),dtype=float)
    t=k*(math.pi/M)
    w=t/(math.sqrt(n)*sigma)
    with np.errstate(divide="ignore"):
        lp=.5*n*(np.log1p(-np.sin(w)**2)+np.log1p(-np.sin(rho*w)**2))
    b=t*c/n
    correction=(np.exp(lp)*B(b)-np.exp(-.5*t*t))
    low=t<5
    il=b[low]
    correction[low]=np.exp(-.5*t[low]**2)*(
        np.expm1(lp[low]+.5*t[low]**2)*B(il)+il**2*(-5+5*il-il**3))
    # Subtract standard normal, adding back its survival analytically.
    a=np.zeros(N-1)
    a[:len(k)]=correction/(k*math.pi)
    K=N//2
    x=np.arange(K+1)*(M/N)
    u=ndtr(-x)
    u[1:]-=dst(a,type=1)[:K]*.5
    u=np.clip(u,0,.5)
    z=ndtri(u)
    g=np.exp(-z*z/2)/math.sqrt(2*math.pi)
    integral=(np.sum(g,dtype=np.longdouble)-(g[0]+g[-1])/2)*np.longdouble(M)/N
    return float((2-4*integral)*(n*n)+10*c*c)

def prediction(n,c,lattice):
    v=n/(rho**(2*math.floor(math.log(n)/(2*math.log(rho)))))
    x,y=lattice
    y=y*math.sqrt(v)
    x=x/math.sqrt(v)
    k4=-2*(1+rho**4)/sigma**4
    return k4**2/96+np.sum(2*np.exp(-y*y)/x**2*B(c*x)**2)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--c",type=float,default=.2)
    cli.add_argument("--powers",type=int,nargs="+",default=[5,6,7,8,9,10,11])
    args=cli.parse_args()
    c=args.c
    print(vars(args))
    print("n raw scaled-post-1 scaled-post-2 predicted-post change-in-grid abs-diff")
    lattice=centers(100)
    for k in args.powers:
        n=2**k
        raw=observed(n,c)[0]
        u=finite_after(n,c,96,6)
        v=finite_after(n,c,192,9)
        pred=prediction(n,c,lattice)
        print(n,*["%.10g"%z for z in (raw,u,v,pred,abs(u-v),abs(v-pred))],flush=True)
