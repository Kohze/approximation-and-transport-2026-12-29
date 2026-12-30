"""First harmonic and pressure factors by a finite Taylor matrix.
Ball arithmetic for intermediate operations. Truncation errors are
not certified, so these are numerical tests only.
"""
import json
from pathlib import Path
from math import comb
from flint import arb,arb_mat,ctx
import mpmath as mp
ctx.prec=620
mp.mp.dps=92
A=6/arb.pi()**2

def matrix(s,N,C,last=False):
    K=C.nrows()
    v=2*s
    if last:
        z=[(N+arb(1)/2)**(-v-h) for h in range(2*K-1)]
    else:
        z=[(v+h).zeta(arb(3)/2)-(v+h).zeta(N+arb(3)/2) for h in range(2*K-1)]
    M=arb_mat(K,K)
    for j in range(K):
        w=arb(1)
        for i in range(K):
            M[i,j]=w*z[i+j]
            w=w*(v+i+j)/(2*(i+1))
    return M*C

def mid(c):
    return arb_mat(c.nrows(),c.ncols(),
            [a.mid() for a in c.entries()])

def vectors(B):
    K=B.nrows()
    B=mid(B)
    Id=arb_mat(K,K)
    for i in range(K):Id[i,i]=1
    x=arb_mat(K,1,[1]*K)
    y=x
    # Inverse iteration near the simple root. Keep the final
    # eigenvalue away from the pole until the final normalization.
    shift=arb(1)+arb('1.e-6')
    for _ in range(7):
        x=mid((Id*shift-B).solve(x))
        x=mid(x/x[0,0])
        y=mid((Id*shift-B.transpose()).solve(y))
        y=mid(y/y[0,0])
    l=y.transpose()
    lam=(l*B*x)[0,0]/(l*x)[0,0]
    assert abs(lam-1)<arb('.001')
    return x,l,lam

def sample(N,K):
    C=arb_mat(K,K,[(-2)**i*comb(j,i) if i<=j else 0
                      for i in range(K) for j in range(K)])
    T=mp.mpf(N)+mp.mpf('.5')
    s=arb(str(mp.findroot(lambda x: 1/mp.zeta(2*x-1)
                        +2*T**(1-2*x)/((2*x-1)*mp.zeta(2*x)),1-1/T)))
    B=matrix(s,N,C)
    r,l,lam=vectors(B)
    step=arb('1e-18')
    deriv=(matrix(s+step,N,C)-matrix(s-step,N,C))/(2*step)
    digit=matrix(s,N,C,last=True)
    total=(l*B*r)[0,0]
    p=(l*digit*r)[0,0]/total
    chi=-(l*deriv*r)[0,0]/total
    co=arb_mat(K,1)
    w=arb(-1)
    for j in range(0,K,2):
        co[j,0]=w
        w=-w*arb.pi()**2/((j+1)*(j+2))
    m=(l*co)[0,0]
    Z=p/(chi*A)*N**4*(m/(2*A))**2
    diff=(Z-1)*N-8*A*arb(N).log()
    assert diff.is_finite() and diff.rad()<arb('1.e-10')
    return dict(order=K,N=N,Z=float(Z),scaled=float((Z-1)*N),
                remaining=float(diff),mark=float(p),chi=float(chi),cosine=float(m))

if __name__=="__main__":
    results=[]
    for n in (100,10**3,10**4,10**6,10**8,10**10):
        pair=[sample(n,k) for k in (80,96)]
        print(n,[(a["scaled"],a["remaining"]) for a in pair],flush=True)
        assert abs(pair[0]["remaining"]-pair[1]["remaining"])<1.e-7
        results.extend(pair)
    Path(__file__).with_name("harmonic.json").write_text(
        json.dumps(results,indent=2)+"\n",encoding="utf-8")
