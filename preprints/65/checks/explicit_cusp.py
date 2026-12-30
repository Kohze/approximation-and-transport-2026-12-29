"""Directed integer test for the rational cusp T = 513/2 (draft 65).

Use Python >=3.11. NumPy is needed only to make proposals.
python explicit_cusp.py --propose
python explicit_cusp.py
The second command needs only the supplied JSON proposal and standard library.
"""
import json,sys,time,hashlib
from pathlib import Path
from math import gcd,isqrt
from fractions import Fraction as F
S=10**14
POWER=10**10
GRID=65536
L=32
M=2048
# Verify rays modulo four by their two opposite representatives.
rays=[(1,0),(1,1),(1,2),(1,3),(0,1),(2,1)]
def find(x,y):
    i,=[k for k,(a,b) in enumerate(rays) if any(((a-t*x)%4==0 and (b-t*y)%4==0) for t in (1,3))]
    return i
def step(g,j):
    x,y=rays[g]
    return find(y-j*x,x)
def cases():
    for m,upper,e in [(1,False,176),(1,True,140),(6,False,256),(6,True,208)]:
        cap=[(256 if upper else 254) if g!=4 else (64 if upper else 62) for g in range(m)]
        goal=GRID-e
        tab=[[step(g,j) if m>1 else 0 for j in range(1,257)] for g in range(m)]
        yield str(e),goal,upper,cap,tab

def proposal(e,cap,tab):
    import numpy as np
    # Positive continuous broken lines on the coarse grid.
    n=len(cap)
    x=np.arange(L+1)/L
    V=np.ones((n,L+1))
    j=np.arange(1,257)[:,None]
    p=((1+x)/((j+x)*(j+1+x)))**(e/GRID)
    f=L/(j+x)
    z=np.minimum(L-1,f.astype(int));f-=z
    idx=np.array(tab)[:,:,None]
    for _ in range(128):
        W=p*((1-f)*V[idx,z]+f*V[idx,z+1])
        W=np.stack([W[i,:k,:].sum(axis=0) for i,k in enumerate(cap)])
        V=W/W.max()
    return np.rint(V*POWER).astype('int64').tolist()

def power(x,y,e,upper):
    u=int(upper)
    v=(x*S+u*(y-1))//y
    prod=S
    for bit in range(15,-1,-1):
        v=isqrt(v*S-1)+1 if upper else isqrt(v*S)
        if e>>bit&1:prod=(prod*v+u*(S-1))//S
    return prod

def prob(j,x):
    return ((M+x)*M,(j*M+x)*((j+1)*M+x))
def edge(i,j,upper):
    a,b=prob(j,i);c,d=prob(j,i+1)
    if upper and j==2 and i*i+2*M*i<=M*M<=(i+1)**2+2*M*(i+1):
        return 3*S-isqrt(8*S*S),S
    return (a,b) if (a*d>=b*c)==upper else (c,d)
def extremes(v,n,t,u):
    # Evaluate at the two endpoints n/t,n/u of the scaled image.
    # Their distance is <=1. Include the possible interior vertex.
    k,a=divmod(n,t);l,b=divmod(n,u)
    assert 0<=l<=k<L+1 and k-l<=1
    x=t*v[k]+a*(v[k+1]-v[k]) if a else t*v[k]
    y=u*v[l]+b*(v[l+1]-v[l]) if b else u*v[l]
    w=v[k] if k>l else (v[k] if a==0 else None)
    if w is None:return min(x//t,y//u),max((x+t-1)//t,(y+u-1)//u)
    return min(x//t,y//u,w),max((x+t-1)//t,(y+u-1)//u,w)

def certify(e,upper,cap,tab,V):
    assert M%L==0
    assert len(V)==len(cap) and all(len(v)==L+1 and all(type(y) is int and y>0 for y in v) for v in V)
    vals=[ [power(*edge(i,j,upper),e,upper) for j in range(1,257)] for i in range(M)]
    min_gap=None
    for g,v in enumerate(V):
        for i in range(M):
            k,r=divmod(i*L,M)
            u=M*v[k]+r*(v[k+1]-v[k]);z=u+L*(v[k+1]-v[k])
            rhs=(min(u,z) if upper else max(u,z))*S
            total=0
            for j in range(1,cap[g]+1):
                t=j*M+i
                a,b=extremes(V[tab[g][j-1]],L*M,t,t+1)
                total+=vals[i][j-1]*(b if upper else a)
            delta=rhs-M*total if upper else M*total-rhs
            if min_gap is None or delta<min_gap:min_gap=delta
    return min_gap

if __name__=='__main__':
    assert __debug__
    for x in range(4):
        for y in range(4):
            if gcd(x,y,4)!=1:continue
            assert (find(x,y)==2)==(gcd(2*x-y,2*y,4)==4)
    p=Path('cusp-vectors.json')
    if '--propose' in sys.argv:
        out={}
        for name,e,upper,cap,tab in cases():out[name]=proposal(e,cap,tab)
        p.write_text(json.dumps(out,indent=2))
    else:
        out=json.loads(p.read_bytes())
        meta=dict(coarse=L,mesh=M,denominator=GRID,real_T='513/2',
                  digest=hashlib.sha256(p.read_bytes()).hexdigest(),tests={})
        for name,e,upper,cap,tab in cases():
            t=time.monotonic()
            gap=certify(e,upper,cap,tab,out[name])
            print(name,gap,round(time.monotonic()-t,1),flush=True)
            meta['tests'][name]=dict(numerator=e,upper=upper,caps=cap,gap=gap,rows=M*len(cap),edges=M*sum(cap))
        assert all(r['gap']>0 for r in meta['tests'].values())
        Path('cusp-certified.json').write_text(json.dumps(meta,indent=2))
