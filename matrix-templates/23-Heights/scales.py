"""Exact one-row response and finite-scale face solver.
The physical normalized loss is 1-J. The input lower and upper readings
use the normalization of Height-Constraints.tex.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement
from fractions import Fraction as F
from pathlib import Path
import sys,json,random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"18-Windows"))
from windows import simplex
from heights import spread

def chains(d):
    def rec(A,B):
        if A==B==0:
            yield []
        for a,b in [(A-1,B),(A,B-1)]:
            if min(a,b)>=0:
                for q in rec(a,b):
                    yield [(A,B)]+q
    h=(d-1)//2
    for q in rec(h,h):
        yield ([(d//2,d//2)] if d%2==0 else [])+q

def width(d,state):
    a,b=state
    return F(2) if a*b else F(d,d-a-b)

def mass(d,state):
    a,b=state
    return d*(a+b)-2*a*b

def reconstruct(d,chain,ts):
    z=[F(0)]*d
    rates=[]
    for (a,b),x,y in reversed(list(zip(chain,[F(0)]+ts,ts))):
        assert x<=y
        u=d-a-b
        v=F(b-a,u) if u else F(0)
        z=[p-(y-x)*speed for p,speed in zip(z,[1]*a+[v]*u+[-1]*b)]
        assert z==sorted(z)
    return tuple(u-z[0] for u in z)

def balanced(z,e):
    # Independent sweep over endpoint values of the box.
    values=sorted(set(x+w for x in z for w in (-e,e)))
    S=sum(z)
    prior=None
    for t in values:
        row=tuple(min(x+e,max(x-e,t)) for x in z)
        v=sum(row)
        if v==S:return row
        if v>S:
            y,u=prior
            f=(S-u)/(v-u)
            return tuple(a+f*(b-a) for a,b in zip(y,row))
        prior=row,v
    raise AssertionError

def reading(d,chain,ts,e):
    return sum(mass(d,v)*max(F(0),b-max(a,e)) for v,a,b in zip(chain,[F(0)]+ts,ts))

def events(d,W,tests):
    n=len(W)
    B=[a-b for a,b in zip(W,W[1:]+[F(0)])]
    assert all(v>=0 for v in B)
    basis=sorted(set([F(0),F(1)]+[z for z in tests if z<=1]))
    for y in combinations_with_replacement(basis,n):
        if sum(a*b for a,b in zip(B,y))<=1:yield list(y)
    # A vertex on the width plane can have one further constant run.
    for i in range(n):
        for j in range(i+1,n+1):
            b=sum(B[i:j])
            if not b:continue
            for y in combinations_with_replacement(basis,n-(j-i)):
                known=sum(a*t for a,t in zip(B[:i]+B[j:],y))
                v=(1-known)/b
                if v<=0 or v>1 or v in basis:continue
                if (i and y[i-1]>v) or (i<len(y) and y[i]<v):continue
                yield list(y[:i])+[v]*(j-i)+list(y[i:])

def columns(d,points,scale):
    if scale=="infty":return {(F(1),)*len(points):(F(0),)*d}
    tests=[c*scale for c in points]
    M=d*d//4
    out={}
    for chain in chains(d):
        W=[width(d,s) for s in chain]
        for ts in events(d,W,tests):
            J=tuple(1-reading(d,chain,ts,e)/M for e in tests)
            if J in out:continue
            z=reconstruct(d,chain,ts)
            assert z[-1]<=1
            assert J==tuple(1-spread(balanced(z,e))/M for e in tests)
            out[J]=z
    return out

def solve(data):
    d=data["dimension"]
    points=list(map(F,data["constants"]))
    scale=[(F(w),F(z) if z!="infty" else z) for w,z in data["scales"]]
    L=list(map(F,data["lower"]));U=list(map(F,data["upper"]))
    assert d>=2 and sum(w for w,_ in scale)==1 and min(w for w,_ in scale)>0
    assert points and min(points)>0 and all(z=="infty" or z>=0 for w,z in scale)
    assert len(L)==len(U)==len(points)
    assert all(0<=a<=b<=1 for a,b in zip(L,U))
    tab=[(k,v,z) for k,(w,t) in enumerate(scale) for v,z in columns(d,points,t).items()]
    A=[[v[i] for k,v,z in tab] for i in range(len(points))]
    rhs=list(U)
    A.extend([[-p for p in r] for r in list(A)])
    rhs.extend([-u for u in L])
    for j,(w,t) in enumerate(scale):
        row=[F(int(k==j)) for k,v,z in tab]
        A.extend([row,[-x for x in row]])
        rhs.extend([w,-w])
    out=[]
    for i in range(len(points)):
        for edge in ["low","high"]:
            b=rhs.copy()
            if edge=="low":b[i]=L[i]
            else:b[i+len(points)]=-U[i]
            v,cert=simplex(A,b,[F(0)]*len(tab))
            obj=dict(constant=points[i],face=edge)
            if v is None:
                obj["farkas"]=cert
            else:
                obj["mixture"]=[dict(scale=scale[k][1],shape=z,weight=p)
                            for p,(k,J,z) in zip(v,tab) if p]
            out.append(obj)
    return dict(columns=len(tab),feasible=all("mixture" in a for a in out),faces=out)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("case",type=Path,nargs="?")
    cli.add_argument("--trials",type=int,default=5)
    cli.add_argument("--max-d",type=int,default=6)
    cli.add_argument("--seed",type=int,default=231922)
    args=cli.parse_args()
    assert __debug__
    if args.case:
        print(json.dumps(solve(json.loads(args.case.read_text(),parse_float=F)),default=str,indent=2))
    else:
        rng=random.Random(args.seed)
        c=Counter()
        for d in range(2,args.max_d+1):
            for chain in chains(d):
                W=[width(d,s) for s in chain]
                for _ in range(args.trials):
                    t=[F(rng.randrange(9),rng.randrange(1,8)) for s in chain]
                    den=max(1,sum(a*b for a,b in zip(t,W)))
                    ts=[sum(t[:i+1])/den for i in range(len(t))]
                    x=reconstruct(d,chain,ts)
                    assert x[-1]==sum(a*b for a,b in zip(t,W))/den
                    for a,b in zip([F(0)]+ts,ts+[F(1)]):
                        for e in [a,(a+b)/2]:
                            assert reading(d,chain,ts,e)==spread(balanced(x,e))
                            c["samples"]+=1
                    c["rows"]+=1
                c["chains"]+=1
            print(d,dict(c),flush=True)
        print("All checks passed.",args)
