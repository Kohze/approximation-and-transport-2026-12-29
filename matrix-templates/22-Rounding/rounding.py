"""Exact tests of a cofinal upper path, binary refinements, lag inequality
and discrepancy control. We split the hull at actual determinant events
rather than traversing a very fine common denominator on flat pieces.
"""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import random,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"17-Matrices"))
from bridge import prefixes,verify_path
from patches import at,generate,slope,split_on,coarsened
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"19-Profiles"))
from rotation import steps

def hull(z):
    S=[]
    for j in range(len(z)):
        while len(S)>=2:
            i,k=S[-2:]
            if (z[k]-z[i])*(j-k)<(z[j]-z[k])*(k-i):break
            S.pop()
        S.append(j)
    return tuple(F(z[j]-z[i],j-i) for i,j in zip(S,S[1:]) for _ in range(j-i))

def det(z,t):
    i,j,k=t
    return (k-i)*z[j]-(k-j)*z[i]-(j-i)*z[k]

def coarse(P,m,N,C,cnt):
    d=len(P[0][1])
    E=2*m+2
    W=m+2*E
    A=(4*E+C+2)//2+1
    assert 2*A>4*E+C+2
    common=lcm(*range(1,2*d*W+1))
    DD=lcm(*range(1,d+1))
    times=[t for t,_ in P]
    raw=[at(P,F(i)) for i in range(N+1)]
    V=[[u//1 for u in prefixes(r)] for r in raw]
    valid=[False]*(d+1)
    for i in range(N):
        a,b=bisect_right(times,i),bisect_right(times,i+1)
        X=[raw[i]]+[r for _,r in P[a:b]]+[raw[i+1]]
        if X[-1]==X[-2] and len(X)>2:X=X[:-1]
        t,x=P[b-1]
        if t==i+1:
            t,x=P[b-2]
        speed=prefixes(slope(x,raw[i+1],i+1-t))
        for j in range(1,d):
            good=all(r[j-1]<r[j] for r in X)
            if good:
                assert speed[j].denominator==1
                V[i+1][j]=V[i][j]+int(speed[j])
                cnt["good"]+=1
                if not valid[j]:cnt["starts"]+=1
            valid[j]=good
        assert all(abs(a-b)<=m+1 for a,b in zip(V[i+1],prefixes(raw[i+1])))
    Z=[[x+A*j*(d-j) for j,x in enumerate(z)] for z in V]
    out=[(F(0),hull(Z[0]))]
    for i in range(N):
        X,Y=Z[i:i+2]
        roots={F(1)}
        for w in combinations(range(d+1),3):
            a,b=det(X,w),det(Y,w)
            assert abs(a-b)<=2*d*W
            if a*b<0:
                t=F(a,a-b)
                assert common%t.denominator==0
                roots.add(t)
        start=F(0)
        for t in sorted(roots):
            row=lambda u:hull(tuple(x+u*(y-x) for x,y in zip(X,Y)))
            new=row(t)
            assert row((start+t)/2)==tuple((x+y)/2 for x,y in zip(out[-1][1],new))
            assert all((common*DD)%v.denominator==0 for v in new)
            out.append((i+t,new))
            start=t
        cnt["extra_events"]+=len(roots)-1
    verify_path(out,m,joins=False)
    return out,2*(E+A*d*d)

def sigma(v,m):
    return sum((len(v)-1-i)*w for i,w in enumerate(v))-F(m*(m-1),2)

def slopes_at(P,t):
    i=bisect_right([u for u,_ in P],t)-1
    u,x=P[i]
    v,y=P[i+1]
    return slope(x,y,v-u)

def binary(a,b,T,cnt):
    d=len(a)
    cut=[0]+[j for j in range(1,d) if a[j]>a[j-1] or b[j]>b[j-1]]+[d]
    v=slope(a,b,T)
    parts=[]
    for i,j in zip(cut,cut[1:]):
        k=j-i
        p=sum(v[i:j])
        assert p.denominator==1
        p=int(p)
        unit=T/k
        if p in (0,k):path=[(F(0),a[i:j]),(T,b[i:j])]
        else:
            cnt["rotations"]+=1
            path=[(F(0),a[i:j])]
            cycle=list(steps(k,p))
            for l in range(k):
                w=cycle[l%len(cycle)][2]
                path.append(((l+1)*unit,tuple(x+u*unit for x,u in zip(path[-1][1],w))))
            assert path[-1][1]==b[i:j]
        parts.append(path)
    times=sorted(set(t for P in parts for t,x in P))
    raw=lambda t:tuple(v for P in parts for v in at(P,t))
    crossings=set()
    for u,w in zip(times,times[1:]):
        x=raw(u);y=raw(w)
        for i,j in combinations(range(d),2):
            A=x[j]-x[i]
            B=y[j]-y[i]
            if A*B<0:crossings.add(u+(w-u)*A/(A-B))
    cnt["crossings"]+=len(crossings)
    Q=[(u,tuple(sorted(raw(u)))) for u in sorted(set(times)|crossings)]
    assert Q[0][1]==a and Q[-1][1]==b
    for (u,x),(w,y) in zip(Q,Q[1:]):
        assert set(slope(x,y,w-u))<={0,1}
        assert tuple(sorted(raw((u+w)/2)))==tuple((l+r)/2 for l,r in zip(x,y))
    return Q

def lag(P,Q,E,d,cnt):
    # A shift safely larger than 2dE. Test the delayed score exactly.
    h=2*d*E+1
    C=h+2*E
    N=Q[-1][0]
    if h>=N:return
    cuts=sorted({F(0),N-h}|{t for t,_ in Q if 0<t<N-h}|
                {t-h for t,_ in split_on(P,[C]) if h<t<N})
    for a,b in zip(cuts,cuts[1:]):
        old=coarsened(at(Q,a),at(Q,b),b-a,F(0))
        new=coarsened(at(P,a+h),at(P,b+h),b-a,C)
        assert old<=new
        cnt["lag_cells"]+=1
        if new<d*d//4:cnt["lag_nonfull"]+=1

def run(P,m,C,cnt):
    d=len(P[0][1])
    N=int(P[-1][0])
    verify_path(P,m,joins=False)
    H,E=coarse(P,m,N,C,cnt)
    W=split_on(P,[C])
    times=sorted(set(t for t,x in W)|set(t for t,x in H))
    target={F(0):F(0)}
    for t,u in zip(times,times[1:]):
        x,y=at(P,t),at(P,u)
        X,Y=at(H,t),at(H,u)
        assert max(abs(a-b) for a,b in zip(x,X))<=E
        low=sigma(slope(x,y,u-t),m)
        nominal=coarsened(x,y,u-t,C)
        high=coarsened(X,Y,u-t,F(0))
        assert low<=nominal<=high
        ratio=F(int(t)%4,3)
        target[u]=target[t]+(low+ratio*(nominal-low))*(u-t)
        cnt["dominance"]+=1
    Q=[H[0]]
    acc=F(0)
    for (t,x),(u,y) in zip(H,H[1:]):
        if acc<=target[t]:
            acc+=coarsened(x,y,u-t,F(0))*(u-t)
            Q.append((u,y))
            cnt["high"]+=1
        else:
            B=binary(x,y,u-t,cnt)
            value=verify_path(B,m,joins=False)
            assert value==sigma(slope(x,y,u-t),m)*(u-t)
            acc+=value
            Q.extend((t+s,z) for s,z in B[1:])
            cnt["binary"]+=1
        assert abs(acc-target[u])<=(E+1)*d*d
    assert verify_path(Q,m,joins=False)==acc
    actual=max(max(abs(a-b) for a,b in zip(at(P,t),at(Q,t)))
               for t in sorted(set(t for t,x in P)|set(t for t,x in Q)))
    assert actual<=E+1
    lag(P,Q,actual,d,cnt)
    lag(Q,P,actual,d,cnt)
    cnt["paths"]+=1

def main():
    cli=ArgumentParser()
    cli.add_argument("--rounds",type=int,default=2)
    cli.add_argument("--max-d",type=int,default=5)
    cli.add_argument("--time",type=int,default=35)
    cli.add_argument("--seed",type=int,default=220417)
    opt=cli.parse_args()
    assert __debug__
    rng=random.Random(opt.seed)
    c=Counter()
    for d in range(2,opt.max_d+1):
        for m in range(1,d):
            for j in range(opt.rounds):
                P=generate(d,m,55,rng)
                U=P[-1][0]
                N=F(opt.time)
                if U>=N:
                    P=[(t,x) for t,x in P if t<N]+[(N,at(P,N))]
                else:
                    P=[(t*N/U,tuple(a*N/U for a in x)) for t,x in P]
                run(P,m,rng.randrange(9),c)
        print(d,dict(c),flush=True)
    print("All checks passed.",opt)
if __name__=="__main__":main()
