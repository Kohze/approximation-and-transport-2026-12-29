"""Numerical probes of the binary maximization in the last section of 67.
Requires NumPy. These are finite floating point tests, not certificates.
No extremum at infinite support is computed. Raw counters and results
are rounded to keep irrelevant differences between BLAS versions small.
"""
import os
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
    os.environ[k]='1'
from math import log,exp,sinh,cosh,log1p,sqrt
import numpy as np
from pathlib import Path
import json
assert __debug__

def weights(p,s,a):
    # Local log ratio to the ordinary factor.
    if a==0:return p**(-s)*np.exp(2*s*np.log(p)/(p+1))
    return p**(-s)*np.exp((s/a)*(np.log1p(p**(2*a-1))-np.log1p(1/p)))

def exact_site(v):
    # Solve the stationarity equation in the ratio of the two amplitudes.
    if v>=1:return log(2),v-log(2)
    a=1e-40;b=1
    for _ in range(120):
        r=(a+b)/2
        if (-2*r*log(r))/(1-r*r)>v:b=r
        else:a=r
    r=(a+b)/2;u=r*r/(1+r*r)
    H=-u*log(u)-(1-u)*log1p(-u)
    return H,2*v*r/(1+r*r)-H

def cubes(s,a):
    p=np.asarray([2.,3.,5.,7.]);t=weights(p,s,a)
    B=np.array([[1.]])
    for h in t:B=np.kron(B,[[1.,h],[h,1.]])
    vals=np.zeros((17,2))
    # A translated support contains zero. Translation leaves all entries unchanged.
    for mask in range(1,1<<16,2):
        idx=[i for i in range(16) if mask>>i&1]
        k=len(idx);b=B[np.ix_(idx,idx)]
        vals[k]=np.maximum(vals[k],[np.linalg.eigvalsh(b)[-1],b.sum()/k])
    assert abs(vals[16,0]-np.prod(1+t))<1e-10
    gaps=[]
    for j in range(1,201):
        z=j/200
        U=sum((log1p(x)-z*log(2)) if x>=2*z else z*exact_site(x/z)[1] for x in t)
        gaps.extend(U+z*log(i)-log(vals[i,0]) for i in range(1,17))
    assert min(gaps)>-1e-11
    # Without extra outside primes the indicator comparison uses sizes <= n.
    for i in range(1,17):
        assert vals[i,1]<=vals[i,0]+1e-10
        assert vals[i,0]<=(1+log(i))*max(vals[1:i+1,1])+1e-10
    return {'s':s,'a':a,'minimum_gap':round(min(gaps),9),
            'spectral_max':[round(x,8) for x in vals[1:,0]],
            'indicator_max':[round(x,8) for x in vals[1:,1]]}

def table():
    x=np.arange(20*16384,0,-1)/16384
    v=x/np.sinh(x);u=1/(1+np.exp(2*x))
    H=np.log1p(np.exp(-2*x))+2*x*u
    D=1/np.cosh(x)
    return np.append(v,1.),np.append(H,log(2)),np.append(v*D-H,1-log(2))
V,H,Phi=table()
def profile(v):
    assert np.min(v)>=V[0]
    return np.interp(v,V,H),np.interp(v,V,Phi)+np.maximum(v-1,0)

def selected(t,z,Honly=False):
    a=t/z
    if Honly:return np.interp(a,V,H).sum()
    return np.log1p(t).sum()-t.sum()+z*profile(a)[1].sum()

def minimize(t,s,L,X):
    # Bisection in the dual parameter, on the same finite prime set throughout.
    a,b=0.005*X,4*X
    for _ in range(36):
        M=(a+b)/2;z=M**(-s)
        if selected(t,z,True)<L:a=M
        else:b=M
    assert abs(selected(t,z,True)-L)<1e-7*L
    return M,float(selected(t,z)+z*L)

def sweep(p,s,X):
    x=log(X)
    a=s/2
    z=X**(-s)
    L=selected(p**(-s),z,True)
    J=weights(p,s,0)
    Y0,B0=minimize(J,s,L,X)
    Y1,B1=minimize(weights(p,s,a),s,L,X)
    rows=[]
    for xi in ([-1,0,1] if s<.875 else [-.5,0,.5]):
        assert 0 < a+xi/(2*x) < .5
        t=weights(p,s,a+xi/(2*x))
        assert np.min(t)>0 and np.max(t)<1
        Y,B=minimize(t,s,L,X)
        # Compare minimum gaps to the two evaluations in the proof.
        gaps=[selected(t,R**(-s))-selected(J,R**(-s)) for R in [Y,Y0]]
        assert gaps[0]-1e-6<B-B0<gaps[1]+1e-6
        m=p<=X
        raw=np.log1p(t[m]).sum()-np.log1p(J[m]).sum()
        # Independent convergent series for 2 integral_0^1 (exp(xi*u)-1)/u du.
        g=1.;boundary=0.
        for k in range(1,51):
            g*=xi/k;boundary+=2*g/k
        rows.append(dict(xi=xi,finite_difference=round(B-B0,7),
           cumulative=round(float(raw),7),shift_from_critical=round(B-B1,7),
           predicted_infinite_limit=round(boundary,7),relative_Y=round(Y/X,7)))
    return dict(s=s,X=X,log_budget=round(float(L),6),rows=rows)

if __name__=='__main__':
    out={}
    v=np.exp(np.linspace(-14,2,4000))
    h,phi=profile(v)
    ref=np.array([exact_site(x) for x in v])
    assert np.max(abs(ref[:,0]-h))<1e-8 and np.max(abs(ref[:,1]-phi))<1e-8
    out['profile_comparisons']=len(v)
    out['cube_tests']=[]
    for s in [.6,2/3,.75,.9]:
        for a in [0,s/4,s/2,s/4+.25,.5]:
            out['cube_tests'].append(cubes(s,a))
        print('cube probe complete',s,flush=True)
    flags=np.ones(2**23+1,dtype=bool);flags[0:2]=False
    for i in range(2,1+int(sqrt(len(flags)))):
        if flags[i]:flags[i*i::i]=False
    p=np.flatnonzero(flags).astype(float)
    out['prime_cutoff']=2**23
    out['prime_count']=len(p)
    out['sweep']=[]
    for s in [2/3,.75,.875]:
        for X in [256,4096,65536,262144]:
            item=sweep(p,s,X)
            print('finite cutoff',s,X,item['rows'][1],flush=True)
            out['sweep'].append(item)
    Path('spectral-probe.json').write_bytes((json.dumps(out,indent=2)+'\n').encode())
