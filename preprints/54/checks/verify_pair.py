"""Finite-window calculation for K(x)=12 and K(x+1/2)=14, Q=2.
Usage: python verify_pair.py 2   # argument is the observation radius
NumPy, SciPy, and verify_scalar.py required. No optimization flag.
"""
from verify_scalar import (ends,window,extremal,power,BITS,GRID,POWER,S)
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
import numpy as np
from itertools import permutations
from math import gcd,floor,ceil
from pathlib import Path
import sys,time,json,hashlib
# In F_2^2, 1 means (0,1), 2 means (1,0), 3 means (1,1).
def T(c):
    p,q=divmod(c,2)
    return min(2*t//gcd(p+j*q,2)**2 for j,t in enumerate([12,14]))
assert [T(i) for i in [1,2,3]]==[6,24,7]

def step(a,b,t):return b,a^(b if t%2 else 0)
def states(R):
    def rec(a,b,w):
        if len(w)==2*R:yield (a,b,w)
        else:
            for t in range(1,T(b)):
                yield from rec(*step(a,b,t),w+(t,))
    for a,b in permutations([1,2,3],2):yield from rec(a,b,())

def valid_state(z):
    a,b,w=z
    for t in reversed(w):
        a,b=b^(a if (t&1) else 0),a
        assert 1<=t<T(b) and a!=b and a*b
    return True

def edges(G,R,at,upper,index):
    # Recover the class at the centre by inverting the last R-1 transitions.
    a,b,w=G[at];u,v=a,b
    for t in w[R+1:][::-1]:
        u,v=v^(u if t%2 else 0),u
    # After the middle digit the first column is its class.
    threshold=T(u);assert w[R]<threshold
    lo,hi=ends(w[::-1])
    for t in range(1,T(b)):
        if not window(w+(t,),threshold,R,upper):continue
        j=index[(*step(a,b,t),w[1:]+(t,))]
        yield j,extremal(t,lo,hi,upper)

def solve(R,upper):
    G=list(states(R));n=len(G);index={z:i for i,z in enumerate(G)}
    assert len(index)==n and all(valid_state(z) for z in G)
    root=index[1,3,(2,)*(2*R)]
    print('states',n,upper,flush=True)
    src=[];dst=[];pr=[]
    for i in range(n):
        for j,(a,b) in edges(G,R,i,upper,index):
            src.append(i);dst.append(j);pr.append(a/b)
    src=np.array(src);dst=np.array(dst);pr=np.array(pr)
    adj=csr_matrix((np.ones(len(src)),(src,dst)),shape=(n,n))
    if upper:
        alive=np.ones(n,dtype=bool)
        while True:
            nxt=adj@alive.astype(float)>0
            if np.array_equal(nxt,alive):break
            alive=nxt
    else:
        _,label=connected_components(adj,directed=True,connection='strong')
        alive=label==label[root]
    keep=alive[src]&alive[dst]
    src=src[keep];dst=dst[keep];pr=pr[keep];del keep,adj
    print('active',int(alive.sum()),'edges',len(pr),flush=True)
    def guess(s):
        coeff=pr**s;v=alive.astype(float)
        for k in range(130):
            # Laziness allows periodic components.
            y=(v+np.bincount(src,weights=v[dst]*coeff,minlength=n))/2
            r=y.max();y/=r
            if np.max(abs(v-y))<1e-13:break
            v=y
        return r,v
    lo=.65;hi=1.
    for _ in range(18):
        mid=(lo+hi)/2
        if guess(mid)[0]>1:lo=mid
        else:hi=mid
    e=ceil(hi*GRID)+2 if upper else floor(lo*GRID)-2
    assert 0<e<GRID
    _,est=guess(e/GRID)
    v=np.maximum(np.rint(est*POWER).astype('int64'),alive.astype('int64')).tolist()
    assert v[root]>0 and all(x>=0 and isinstance(x,int) for x in v)
    # From here all decisions use integers, independent of the sparse matrix.
    # A state with zero upper weight is harmless only if no infinite path starts there.
    outside={i for i in range(n) if v[i]==0}
    rounds=0
    if upper:
        while outside:
            nxt=set()
            for i in outside:
                for j,q in edges(G,R,i,True,index):
                    assert not v[j]
                    if j in outside:nxt.add(i)
            assert len(nxt)<len(outside);outside=nxt;rounds+=1
    # For the weak lower set take any positive initial state, discarding zero ends.
    count=0;min_gap=None
    for i in range(n):
        if v[i]==0:continue
        total=0
        for j,q in edges(G,R,i,upper,index):
            if not v[j]:continue
            count+=1
            total+=power(q,e,upper)*v[j]
        gap=S*v[i]-total if upper else total-S*v[i]
        assert gap>0,(i,gap,e)
        if min_gap is None or gap<min_gap:min_gap=gap
    return dict(numerator=e,denominator=GRID,exponent=e/GRID,min_gap=min_gap,
                states=n,positive=sum(x>0 for x in v),edges=count,rounds=rounds,
                digest=hashlib.sha256(json.dumps(v).encode('ascii')).hexdigest())
if __name__=='__main__':
    assert __debug__
    R=int(sys.argv[1]);assert R in [1,2]
    result={'t':[12,14],'radius':R}
    for upper in [False,True]:
        t=time.monotonic()
        value=solve(R,upper)
        print(value,round(time.monotonic()-t,1),flush=True)
        result['upper' if upper else 'lower']=value
    assert result['lower']['exponent']<result['upper']['exponent']
    Path('pair-%s.json'%R).write_text(json.dumps(result,indent=2))
