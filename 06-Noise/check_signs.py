"""Direct transport for two independent signs. Floating point illustration only.
No transport theorem is used to calculate the two empirical costs.
"""
from pathlib import Path
import math, numpy as np
from scipy.special import ndtri, ndtr
import argparse, time

rho=(1+math.sqrt(5))/2
sigma=math.hypot(1,rho)
def centers(M):
    """Sum over -M <= k <= M and |l-rho*k| <= 12. Each pair of signs once."""
    k=np.arange(M+1,dtype=float)
    allx,ally=[],[]
    for shift in range(-12,13):
        j=np.rint(rho*k)+shift
        mask=(k>0)|((k==0)&(j>0))
        dx=(k[mask]+rho*j[mask])*math.pi/sigma
        dy=(j[mask]-rho*k[mask])*math.pi/sigma
        allx.append(dx);ally.append(dy)
    x,y=np.concatenate(allx),np.concatenate(ally)
    keep=np.abs(y)<=15
    return x[keep],y[keep]

def theory(n,c,lattice):
    v=n/(rho**(2*math.floor(math.log(n)/(2*math.log(rho)))))
    x,y=lattice
    w=2*v*np.exp(-v*y*y)/(x*x)
    arithmetic=np.sum(w)
    response=np.sum(w*np.sin(c*x/math.sqrt(v))**2)
    k4=-2*(1+rho**4)/sigma**4
    return v,arithmetic+k4**2/96,response

def weights(n):
    # Compute individual sign sums from their central binomial mass by ratios.
    assert n%2==0
    m=n//2
    k=np.arange(1,min(m,math.ceil(5.5*math.sqrt(n)))+1)
    right=np.cumprod((m-k+1)/(m+k),dtype=np.longdouble)
    p=np.r_[right[::-1],np.longdouble(1),right]
    p/=p.sum(dtype=np.longdouble)
    return 2*np.arange(-len(k),len(k)+1,dtype=float),p

def symmetric_cost(r,p):
    # Only strictly positive atoms, with the original, non-doubled masses.
    # An atom at zero accounts for any missing mass.
    ids=np.argsort(r)[::-1]
    y=r[ids];q=p[ids]
    u=q.cumsum(dtype=np.longdouble)
    z=ndtri(np.minimum(.5,u.astype(float)))
    g=np.exp(-z*z/2)/math.sqrt(2*math.pi)
    cov=((y[:-1]-y[1:])*g[:-1]).sum(dtype=np.longdouble)+y[-1]*g[-1]
    second=(q*y*y).sum(dtype=np.longdouble)
    return float(2*second+1-4*cov)

def observed(n,c):
    a,p=weights(n)
    # Symmetry: k>0, or k=0 and l>0, represents one of each pair.
    j=len(a)//2
    t=np.concatenate(((a[j+1:,None]+rho*a[None,:]).ravel(),rho*a[j+1:]))
    t=np.abs(t)/(sigma*math.sqrt(n))
    w=np.concatenate(((p[j+1:,None]*p[None,:]).ravel(),p[j]*p[j+1:]))
    old=symmetric_cost(t,w)
    new=symmetric_cost(np.r_[t+c/n,np.abs(t-c/n),c/n],np.r_[w,w,p[j]**2]/2)
    return n*n*old,n*n*(old-new)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--amplitude",type=float,default=.4)
    cli.add_argument("--cut",type=int,default=80000)
    cli.add_argument("--powers",type=int,nargs="+",default=[5,7,9,11,13,14])
    args=cli.parse_args()
    print(vars(args),flush=True)
    lattice=centers(args.cut)
    print("n phase raw-cost series-cost observed-gain series-gain absolute-difference",flush=True)
    for k in args.powers:
        n=2**k
        direct,delta=observed(n,args.amplitude)
        phase,series,predicted=theory(n,args.amplitude,lattice)
        assert direct>0
        print(n,*["%.9g"%v for v in (phase,direct,series,delta,predicted,abs(delta-predicted))],flush=True)
