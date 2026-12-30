"""Independent exact finite-prefix tests of the sign and translation construction.
Only rational arithmetic. A finite rational is a probe of interior convergents,
never itself a point on the proposed irrational level sets.
"""
from collections import deque
from math import gcd
from random import Random
from pathlib import Path
import json

def move(s,d,Q):
    a,b,p,q,e=s
    return (p,q,(a+d*p)%Q,(b+d*q)%Q,-e)

def back(s,d,Q):
    a,b,p,q,e=s
    return ((p-d*a)%Q,(q-d*b)%Q,a,b,-e)

def connect(s,t,Q):
    q=deque([s]);paths={s:[]}
    while q:
        u=q.popleft()
        if u==t:return paths[u]
        for a in [1,2]:
            v=move(u,a,Q)
            if v not in paths:
                paths[v]=paths[u]+[a]
                q.append(v)
    raise AssertionError(t)

def convergents(p,q):
    a,b,c,d=0,1,1,0
    while q:
        t,r=divmod(p,q)
        a,b,c,d=c,d,a+t*c,b+t*d
        yield c,d
        p,q=q,r

def rational(seq):
    p,q=1,0
    for d in reversed(seq):p,q=q+d*p,p
    return p,q

def exercise(Q,levels):
    rng=Random(58+Q)
    assert len(levels)==Q
    for i,x in enumerate(levels):
        for j,y in enumerate(levels):
            assert y*gcd(i-j,Q)**2 <= x*Q*Q
    s=(1,0,0,1,1)
    w=[];marks={}
    def append(seq):
        nonlocal s
        for a in seq:
            w.append(a)
            s=move(s,a,Q)
    for k in [4,8,16]:
        for j,t in enumerate(levels):
            M=t//Q-1
            assert M>=5 and t%Q==0
            for sign in (-1,1):
                append([rng.randrange(1,5) for _ in range(10*k)])
                A=[2]+[1]*(2*k)
                B=[2]+[1]*(2*k-1)+[2]
                # determinant sign, column (-j,1)
                r=goal=(sign%Q,0,(-j)%Q,1,sign)
                for d in reversed(A):r=back(r,d,Q)
                append(connect(s,r,Q));append(A)
                assert s==goal
                marks[len(w)]=(j,sign,k)
                append([M]+B)
    append([2]*8)
    P,D=rational([0]+w)
    # Appending an even number of final twos avoids rational expansion ambiguity.
    parents=list(convergents(P,D))
    assert len(parents)==len(w)+1
    count=0;direct=0
    for j,t in enumerate(levels):
        U,V=P+j*D,Q*D
        actual=set(convergents(U,V))
        for i,(p,q) in enumerate(parents[:-1]):
            u,v=p+j*q,Q*q
            c=gcd(u,v);u//=c;v//=c
            r=U*v-u*V
            assert r and V < t*v*abs(r)
            # Strictly above 2 implies this reduced fraction really is a convergent.
            if V>2*v*abs(r):
                assert (u,v) in actual
                direct+=1
            if i in marks and marks[i][0]==j:
                _,sign,k=marks[i]
                assert (r>0)==(sign>0)
                assert V*(1<<k)>(t*(1<<k)-1)*v*abs(r)
                assert (u,v) in actual
                count+=1
        # Independently inspect every nonterminal convergent of the translated
        # rational. Any unusually high one should come from a tested source pair.
        for u,v in actual:
            r=U*v-u*V
            if not r:continue
            if V>=t*v*abs(r):
                raise AssertionError((j,t,u,v))
    assert count==6*Q
    return dict(Q=Q,levels=levels,digits=len(w),marks=count,matched=direct,
                compared=len(w)*Q,denominator_bits=D.bit_length())

if __name__=='__main__':
    assert __debug__
    trials=[(2,[12,14]),(2,[12,48]),(2,[48,12]),(3,[18,162,162]),(4,[24,96,24,96])]
    # Pairwise bounds at both endpoints, and with composite denominators.
    for q in range(2,12):
        trials.append((q,[6*q**3//(gcd(j,q)**2) for j in range(q)]))
    rows=[]
    for q,levels in trials:
        rows.append(exercise(q,levels))
        print(rows[-1],flush=True)
    Path('direct-pairs.json').write_text(json.dumps(rows,indent=2))
