"""Exact path tests for the maximal-pair schedule.

The finite examples compress the long interval of complete pair tents to
three tents and a tie. Initial and final collars, transitions between
distinct pair means, all interchanges at a time boundary and the odd
dimension extra entry are retained.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"17-Matrices"))
from bridge import advance,verify_path
from patches import at
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"19-Profiles"))
from rotation import steps

def centres(count,D):
    return tuple(F((2*i+1-count)*D,2) for i in range(count) for _ in range(2))

def lift(path):
    # Close from the separated row and return relative coordinates.
    return [(t,tuple(a-t/2 for a in x)) for t,x in path]

def phase(j,D,collar,span,K):
    sep=centres(j,D)
    close=lift(advance(sep,j))
    assert close[-1][1]==(F(0),)*(2*j)
    zeros=close[-1][1]
    end=2*K-collar
    t0=collar+span
    t1=end-span
    assert span>close[-1][0] and t1-t0>20
    # Symmetry of the initial multiset gives a reflected opening.
    out=[(F(0),zeros)]
    for t,x in reversed(close):
        out.append((t0-t,tuple(-v for v in x[::-1])))
    # Several unequal tents, then equality until the closing passage.
    u=t0
    for height in (1,2,4):
        out.extend([(u+height,tuple(v+(1 if i%2 else -1)*F(height,2)
                     for i,v in enumerate(sep))),(u+2*height,sep)])
        u+=2*height
    out.extend((t1+t,x) for t,x in close)
    out.append((2*K,zeros))
    return out,t0,t1

def even_block(l,p,length,K,c,d):
    D=40
    collar=100*d*D
    span=d*d*D
    edge=25*d*d*K
    n=l//gcd(l,p)
    assert length>=2*edge+2*n*K
    mean=F(p,2*l)
    period=2*n*K
    pieces=[(F(0),(F(0),)*(2*l)),(F(edge),(mean*edge,)*(2*l))]
    # Use one whole rotation and leave extra time with all means tied.
    for j,(x,y,v) in enumerate(steps(l,p)):
        offset=edge+j*2*K
        parts=[]
        start=0
        while start<l:
            end=start+1
            while end<l and (x[end],v[end])==(x[start],v[start]):
                end+=1
            if v[start]:
                path,a,b=phase(end-start,D,collar,span,K)
                c["moving_groups"]+=1
                c["nonsingle_groups"]+=int(end-start>1)
            else:
                z=(F(0),)*(2*(end-start))
                path=[(F(0),z),(2*K,z)]
            parts.append((start,end,path))
            start=end
        cuts=sorted(set(t for _,_,q in parts for t,_ in q))
        for t in cuts:
            row=[]
            for L,R,E in parts:
                base=mean*edge+x[L]*K+v[L]*F(t,2)
                dev=at(E,t)
                row.extend(base+w for w in dev)
            if p and a<=t<=b:
                for i in range(1,l):
                    if v[i-1] or v[i]:
                        assert row[2*i]-row[2*i-1]>=F(D,2)
                assert sum(1 for i in range(l) if v[i])==p
            assert max(row)-min(row)<=2*K
            assert sum(row)==p*(offset+t)
            if t:
                pieces.append((offset+t,tuple(row)))
            else:assert pieces[-1]==(offset,tuple(row))
        c["steps"]+=1
    assert pieces[-1][0]==edge+period and len(set(pieces[-1][1]))==1
    pieces.append((length,(mean*length,)*(2*l)))
    return pieces

def check(d,m,c):
    l=d//2
    K=F(100000*d*d)
    n=d-m
    T=200*d**3*K
    parts=[(m,T)] if d%2==0 else [(m-1,T*m/d),(m,T*n/d)]
    assert sum(p*length for p,length in parts)==F(2*l*m,d)*T
    path=[(F(0),(F(0),)*d)]
    for pi,(p,length) in enumerate(parts):
        rows=even_block(l,p,length,K,c,d)
        s,x=path[-1]
        for t,y in rows[1:]:
            a=tuple(z+x[0] for z in y)
            if d%2:
                a=a+(x[-1]+(t if pi==0 else 0),)
                if 0<s+t<T:assert a[-1]>a[-2]
            path.append((s+t,a))
    assert path[-1]==(T,(T*m/d,)*d)
    direct=verify_path(path,m,joins=False)
    dual=[(t,tuple(t-z for z in x[::-1])) for t,x in path]
    assert verify_path(dual,n,joins=False)==direct
    c["paths"]+=2
    c["pieces"]+=2*(len(path)-1)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=10)
    opt=cli.parse_args()
    assert __debug__
    c=Counter()
    for d in range(2,opt.max_d+1):
        for m in range(1,d//2+1):
            check(d,m,c)
        print(d,dict(c),flush=True)
    print("All checks passed.",opt)
