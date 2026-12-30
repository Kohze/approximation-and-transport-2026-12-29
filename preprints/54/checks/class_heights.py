"""Arithmetic spot checks for draft 54, with exact comparisons.
Run under Python >= 3.10, no additional packages required.
"""
from fractions import Fraction as F
from math import gcd,isqrt
from collections import deque
from pathlib import Path
import json

def split_bounds():
    # enclose sqrt(2), use upper and lower bounds on *every* ratio
    s=10**30
    rt=isqrt(2*s*s)
    low=F(rt-s,2*s);high=F(rt+1-s,2*s)
    def interval(w):
        a,b=low,4*high
        c,d=high,4*low
        for digit in reversed(w):
            a,b=1/(digit+b),1/(digit+a)
            c,d=1/(digit+d),1/(digit+c)
        return (a,c),(d,b)
    def ratio(pts,r,lower):
        g=lambda x:x/(1+r*x)
        a,b,c,d=pts
        gap=g(c[1])-g(b[0])
        assert g(c[0])>g(b[1])
        l=min(g(b[0])-g(a[1]),g(d[0])-g(c[1]))/gap
        assert l>lower,(float(l),lower)
        return int(l*10**6)/10**6
    m=(low,high)
    z=[None]+[interval((i,)) for i in range(1,5)]
    u=[None]+[interval((1,i)) for i in range(1,4)]
    results=[]
    for i,bd in enumerate([23,21,13],1):
        for r in [0,1]:
            results.append(ratio([m,z[i+1][1],*z[i]],r,F(bd,10)))
    results.append(ratio([m,z[2][1],z[1][0],u[3][1]],0,F(26,10)))
    for i in (1,2):
        results.append(ratio([*u[i],u[i+1][0],u[3][1]],0,F(12,10)))
    assert 2*(u[3][1][0]-high)>1
    assert 4*F(rt,s)>5+2*high
    # Incoming tail in [0,1/5] from centre, or [1/3,1/2] from outer guard
    for w in [[2],[3],[4],[1,1],[1,2],[1,3]]:
        a,b=F(0),F(1,5)
        for digit in w:a,b=1/(digit+b),1/(digit+a)
        assert high<a<=b<4*low
    return results

def states(Q):
    # A state is (p',q',p,q,sign) mod Q, with pre-step sign stored separately.
    z=(1%Q,0,0,1%Q,1)
    todo=deque([z]);seen={z:0};labels=set()
    while todo:
        w=todo.popleft()
        a,b,p,q,e=w
        assert (a*q-b*p-e)%Q==0
        labels.add((p,q,e))
        for t in (1,2):
            v=(p,q,(a+t*p)%Q,(b+t*q)%Q,-e)
            assert (v[0],v[1],-v[4])==(p,q,e)
            if v not in seen:
                todo.append(v);seen[v]=seen[w]+1
    possible={(p,q,e) for p in range(Q) for q in range(Q) if gcd(p,q,Q)==1 for e in (-1,1)}
    assert labels==possible
    assert len(seen)==Q*len(possible)
    return dict(Q=Q,states=len(seen),labels=len(labels),max_distance=max(seen.values()))

def ratios(Q):
    # Verify all columns of the optimal weight-ratio matrix, reducing to j=0
    # by the bijection (p,q) -> (p+jq,q).
    n=0
    for p in range(Q):
        for q in range(Q):
            if gcd(p,q,Q)>1:continue
            base=gcd(p,Q)
            for i in range(Q):
                a=gcd(p+i*q,Q)*Q;b=base*gcd(i,Q)
                assert a>=b
                if p==0 and q==1%Q:assert a==b
                n+=1
    return n

if __name__=='__main__':
    assert __debug__
    gaps=split_bounds()
    print('Gap lower bounds',gaps,flush=True)
    data={'ratioLower':gaps,'graphs':[],'arithmetic':0}
    for Q in range(1,65):
        data['graphs'].append(states(Q))
        if Q%16==0:print(data['graphs'][-1],flush=True)
    for Q in range(1,129):
        data['arithmetic']+=ratios(Q)
    print('Total arithmetic tests',data['arithmetic'])
    Path('class-heights.json').write_text(json.dumps(data,indent=2))
