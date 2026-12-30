"""Direct continued fraction test. Floating point diagnostics only."""
import os
for tag in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[tag] = "1"
from pathlib import Path
import math, json, sys
import numpy as np
from scipy.special import zeta
from scipy.optimize import brentq
from scipy.linalg import eig
from scipy.fft import rfft, irfft
from scipy.ndimage import map_coordinates, spline_filter
import mpmath as mp
mp.mp.dps = 44
A = float(1/mp.zeta(2))
ell = math.log(2)

def model(T):
    T = mp.mpf(T)
    return float(mp.findroot(lambda s: 1/mp.zeta(2*s-1)
            +2*T**(1-2*s)/((2*s-1)*mp.zeta(2*s)), 1-A/T))

# Chebyshev interpolation matrix at roots. Compute the left
# eigenfunctional as a signed quadrature on those nodes.
def transfer(s,N,K):
    th = math.pi*(np.arange(K)+.5)/K
    x = (1+np.cos(th))*.5
    R = np.cos(th[:,None]*np.arange(K))*(2/K)
    R[:,0] *= .5
    den = np.arange(1,N+1)[:,None]+x
    data = den**(-2*s)
    arg = 2/den-1
    T0,T1 = np.ones_like(arg),arg
    full,last = [],[]
    for _ in range(K):
        v = T0*data
        full.append(v.sum(0))
        last.append(v[-1])
        T0,T1 = T1, 2*arg*T1-T0
    return x,np.array(full).T@R.T,np.array(last).T@R.T

def spectral(N,t,K):
    s = model(N+t)
    x,B,D = transfer(s,N,K)
    val,W = eig(B.T)
    i = np.argmax(val.real)
    nu = W[:,i].real
    nu = nu/nu.sum()
    lam = val[i].real
    price = brentq(lambda k: eig(B-k*D,right=False).real.max()-1,
                   0,2,xtol=1.e-13)
    return s,x,nu,lam,price

def compute_H(K=30):
    # Monomial collocation at Chebyshev nodes, imposing h(0)=0.
    X = [(1+mp.cos(mp.pi*(i+mp.mpf('.5'))/K))/2 for i in range(K)]
    B = mp.matrix([[x**j-mp.zeta(2+j,1+x)+(1 if j==0 else 0)
                    for j in range(K)] for x in X])
    v = mp.lu_solve(B,mp.matrix([x-mp.mpf('.5') for x in X]))
    return float(sum(a/(j+1) for j,a in enumerate(v)))

def tables(N,s,x,nu,B):
    # Tail mass for all siblings with next digit >= a, where
    # z = a + q'/q and v = q'/q are the two table arguments.
    grid = np.arange(B//2,(N+3)*B)/B
    coeff = spline_filter(np.concatenate([zeta(2*s,grid[i:i+4096,None]+x)@nu
                                 for i in range(0,len(grid),4096)]))
    def mass(a,v):
        return (map_coordinates(coeff,[B*(a+v-.5)],prefilter=False) -
                map_coordinates(coeff,[B*(N+.5+v)],prefilter=False))
    return mass

def histogram(N,s,lam,mass,M):
    # Start with P(Y<=x). The event that the first digit exceeds
    # floor(1/x) is included. In the equal branch the orientation
    # reverses, so the parent re-enters with alternating sign.
    # An entire equal branch has to be added before subtracting
    # the next lower-tail probability.
    grid = np.arange(1,M)/M
    cdf = np.zeros(M+1)
    cdf[-1] = 1.
    idx = np.arange(1,M)
    v = np.zeros(M-1)
    w = np.ones(M-1)
    for depth in range(60):
        keep = (grid > 1/(N+1)) & (abs(w) > 2.e-15)
        if not keep.any():
            break
        idx,grid,v,w = (z[keep] for z in (idx,grid,v,w))
        recip = 1/grid
        a = np.minimum(N,np.floor(recip))
        y = recip-a
        # The inclusive tail applies from digit a, so the
        # Hurwitz table starts at a+v.
        w = w/lam
        cdf[idx] += w*mass(a,v)
        v = 1/(a+v)
        w = -w*v**(2*s)
        grid = y
    else:
        raise ArithmeticError("depth limit")
    p = np.diff(cdf)
    assert p.min()>-5.e-10 and abs(p.sum()-1)<1.e-12
    return p
def compare(N,c,t0,M,K,B,H):
    t = t0+c/N
    s,x,nu,lam,k = spectral(N,t,K)
    coeff = tables(N,s,x,nu,B)
    P = histogram(N,s,lam,coeff,M)
    X = np.arange(1,2*M)/M
    def square(p):
        return irfft(rfft(p,2*M)**2,2*M)[:-1]
    near = round(M*t)
    assert abs(near-M*t)<1.e-9
    I = [np.sign(np.arange(1,2*M)-near-d*M)*.5+.5 for d in (0,1)]
    conv = square(P)
    ratio = sum(conv@(I[d]*((N+X-d)/N)**(-2*s)) for d in (0,1))
    ratio /= conv@(((N+X)/N)**(-2*s))
    D = 1.5-t
    saw = N*N*(square(P-1/M)@(I[0]+I[1]))
    recovered = (ratio-k)*N*N+2*D*H/ell-.5
    return dict(N=N,t0=t0,c=c,mesh=M,order=K,subdivisions=B,s=s,
                mean=N*N*(P@((np.arange(M)+.5)/M-.5)),
                mean_limit=.5-D*H/ell,lambda_check=(lam-1)*N*N*ell,
                saw=saw,price=k,recovered=recovered,
                missing_pairs=(ratio-k)*N*N)
def run(kind):
    H = compute_H()
    print("H",H,flush=True)
    records = []
    for N in ([32,64,128,256] if kind==0 else [64,128,256,512,1024]):
        for t0,c in [(0,.5),(.5,.25),(0,0)]:
            if kind==0 and t0==0 and c==0: continue
            M = (2**(10+kind))*N
            v=compare(N,c,t0,M,28+4*kind,128+128*kind,H)
            records.append(v)
            print(N,t0,c,*(round(v[tag],8) for tag in
                         ["saw","recovered","missing_pairs","mean","mean_limit"]),flush=True)
    Path(__file__).with_name(f"sample{kind}.json").write_text(
             json.dumps(dict(H=H,records=records),indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
    run(int(sys.argv[1]))
