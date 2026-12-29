"""Exact finite test for K(h) in Trajectory-Dimension.tex, not exact fibre dimensions.

Use box(minima={1:(low,high)}, maxima=..., hausdorff=..., packing=...).
Coordinates omitted from the query are unrestricted. A single number denotes
a singleton. The model uses integer powers, including for every rounding.
"""
from pathlib import Path
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import deque
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"11-Graph"))
from spectrum import successors,departures,components,bridge


def gain(a,b):
    return sum((len(a)-1-i)*(y-x) for i,(x,y) in enumerate(zip(a,b)))+sum(
        max(0,y-a[j]) for i,y in enumerate(b) for j in range(i+1,len(b)))


def interval(v):
    if isinstance(v,tuple):
        a,b=map(F,v)
        if b<a: raise ValueError("empty input interval")
        return a,b
    return F(v),F(v)


class Model:
    def __init__(self,d,m):
        assert d>=2 and m>=4
        self.d,self.m=d,m
        p,q=m*m+1,m*m
        self.p,self.q=p,q
        H=1
        while (d-1)*q*q**H>p**H: H+=1
        self.H=H
        W=[q**j*p**(H-j) for j in range(H+1)]
        rows=[]
        for t in combinations_with_replacement(range(H+1),d-1):
            x=t[::-1]+(0,)
            for g in departures(x):
                if g<H: rows.append((x,g))
        self.rows=rows
        ids={u:k for k,u in enumerate(rows)}
        self.w=[tuple(W[j] for j in x) for x,g in rows]
        self.Z=list(map(sum,self.w))
        self.shares=[tuple(F(sum(w[:i]),z) for i in range(1,d))
                     for w,z in zip(self.w,self.Z)]
        base=[[(ids[v],int(j==0),j==u[0][0]) for j,v in successors(u,H)] for u in rows]
        self.base=base
        self.macros=[self.transitions(i) for i in range(len(rows))]
        D=(d-1)*q
        self.adj={}
        for i,edges in enumerate(self.macros):
            for z in range(D+1):
                out=[]
                for j,A,flag,t,r,G in edges:
                    y=(2*(z*t+q*G)+r)//(2*r)
                    assert 0<=y<=D
                    out.append(((flag,A),(j,y)))
                self.adj[i,z]=out

    def transitions(self,i):
        m,p,q=self.m,self.p,self.q
        out=[]
        todo=[(i,0,False)]
        seen=set(todo)
        for k,A,flag in todo:
            t=self.Z[i]*q**A
            r=self.Z[k]*p**A
            if m*q*r>(m+1)*p*t: continue
            if m*r>=(m+1)*t:
                a=[q**A*u for u in self.w[i]]
                b=[p**A*u for u in self.w[k]]
                assert all(x<=y for x,y in zip(a,b))
                G=gain(a,b)
                assert 0<=G<=(self.d-1)*(r-t)
                out.append((k,A,flag,t,r,G))
            for j,inc,marked in self.base[k]:
                v=(j,A+inc,flag or marked)
                if v not in seen:
                    todo.append(v)
                    seen.add(v)
        return out

    def box(self,minima=None,maxima=None,hausdorff=None,packing=None):
        low={k:interval(t) for k,t in (minima or {}).items()}
        high={k:interval(t) for k,t in (maxima or {}).items()}
        H=interval(hausdorff if hausdorff is not None else (0,self.d-1))
        P=interval(packing if packing is not None else (0,self.d-1))
        if min(H[1],P[1])<0: return None
        keep=set()
        for i,row in enumerate(self.shares):
            if (all(row[k-1]>=t[0] for k,t in low.items()) and
                all(row[k-1]<=t[1] for k,t in high.items())):
                keep.add(i)
        ids={u for u in self.adj if u[0] in keep and u[1]>=H[0]*self.q}
        adj={u:[(label,v) for label,v in self.adj[u] if v in ids] for u in ids}
        for S in components(adj):
            edge=next(((u,label,v) for u in S for label,v in adj[u] if label[0] and v in S),None)
            if edge is None: continue
            u,label,v=edge
            contacts=[max(S,key=lambda w:w[1])]
            if contacts[0][1]<P[0]*self.q: continue
            for k,t in low.items():
                contacts.append(next((w for w in S if self.shares[w[0]][k-1]<=t[1]),None))
            for k,t in high.items():
                contacts.append(next((w for w in S if self.shares[w[0]][k-1]>=t[0]),None))
            if None in contacts: continue
            path=[(u,label)]
            for goal in contacts+[u]:
                path.extend(bridge(adj,S,v,goal))
                v=goal
            return path
        return None

    def summary(self,path):
        X=[self.shares[i] for (i,z),label in path]
        Z=[z for (i,z),label in path]
        assert any(label[0] for _,label in path)
        for k,(u,label) in enumerate(path):
            assert (label,path[(k+1)%len(path)][0]) in self.adj[u]
        return tuple(min(x) for x in zip(*X)),tuple(max(x) for x in zip(*X)),F(min(Z),self.q),F(max(Z),self.q)

    def distance(self,precision,minima=None,maxima=None,hausdorff=None,packing=None):
        """Return enclosure for distance to K(h) in the requested projection.
        Add the mathematical model error on both sides for the infinite set.
        """
        precision=F(precision)
        assert precision>0
        def around(x,t): return F(x)-t,F(x)+t
        def test(t):
            return self.box({k:around(x,t) for k,x in (minima or {}).items()},
                            {k:around(x,t) for k,x in (maxima or {}).items()},
                            around(hausdorff,t) if hausdorff is not None else None,
                            around(packing,t) if packing is not None else None)
        l,r=F(0),F(1)
        while test(r) is None: r*=2
        while r-l>precision:
            mid=(r+l)/2
            if test(mid) is None: l=mid
            else: r=mid
        return l,r


def main():
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--meshes",type=int,nargs="+",default=[4,5,6,8])
    args=parser.parse_args()
    for m in args.meshes:
        model=Model(2,m)
        print("d=2 m",m,"H",model.H,"base vertices",len(model.rows),
              "lifted vertices",len(model.adj),"edges",sum(map(len,model.adj.values())),flush=True)
        for t in (F(1,2),F(1,4)):
            p=model.box(minima={1:(0,t)},maxima={1:(0,F(1,2))},packing=(0,1))
            assert p is not None
            a,b,h,P=model.summary(p)
            assert a[0]<=t and b[0]<=F(1,2)
            print("  witness",len(p),"prefix",*(round(float(x),8) for x in (a[0],b[0])),"budgets",h,P)
        assert model.box(minima={1:F(3,5)}) is None
        assert model.box(hausdorff=F(17,16)) is None
        assert model.box(packing=F(17,16)) is None
        q=model.distance(F(1,256),minima={1:F(1,4)},maxima={1:F(1,2)},hausdorff=F(1,2),packing=1)
        print("  distance to finite model",*q)
        print("  general error bound",F(160,m),"before truncation by ambient diameter")


if __name__=="__main__":
    main()
