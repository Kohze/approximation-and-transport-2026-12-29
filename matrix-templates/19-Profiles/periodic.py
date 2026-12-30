"""Exact terminal-segment test and an independent one-period LP.

Read JSON of the form
{"times":[1,2,3,4], "base":[0,1,"1/2"], "cap":[0,1,1]}
with nonnegative rational rates on consecutive intervals.
The polytope computation works for arbitrary such rates. It does not
test whether a supplied rate pair comes from a legal template.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from collections import Counter
import json
from itertools import product
from pathlib import Path
import random,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"18-Windows"))
from windows import simplex

def primitive(t,v):
    delta=[a*(c-b) for a,b,c in zip(v,t,t[1:])]
    s=sum(delta)/(t[-1]-1)
    out=[s]
    for dv in delta:
        s+=dv
        out.append(s)
    assert s==out[0]*t[-1]
    return out[:-1]

class Rates:
    def __init__(self,times,base,cap):
        self.t=list(map(F,times))
        self.base=list(map(F,base))
        self.cap=list(map(F,cap))
        self.n=len(base)
        assert len(cap)==self.n==len(times)-1 and self.n
        assert self.t[0]==1 and all(a<b for a,b in zip(self.t,self.t[1:]))
        assert all(0<=a<=b for a,b in zip(self.base,self.cap))
        self.b=primitive(self.t,self.base)
        self.c=primitive(self.t,self.cap)
        self.rho=self.t[-1]
        self.lo=min(x/t for x,t in zip(self.b,self.t))
        self.hi=max(x/t for x,t in zip(self.c,self.t))
        # a L + b U <= c
        planes=[(-1,0,-self.lo),(0,1,self.hi),(1,-1,0)]
        for i,t in enumerate(self.t[:-1]):
            for j in range(-1,self.n):
                if j<0: s,B,C=0,0,0
                else:
                    k=F(1) if j<=i else 1/self.rho
                    s,B,C=k*self.t[j],k*self.b[j],k*self.c[j]
                planes.extend(((s,-t,B-self.b[i]),(t,-s,self.c[i]-C)))
        self.H=sorted(set(tuple(map(F,pl)) for pl in planes))

    def inside(self,L,U):
        return all(a*L+b*U<=c for a,b,c in self.H)

    def vertices(self):
        # Convex clipping. Preserve isolated points and segments.
        V=[(self.lo,self.lo),(self.hi,self.hi),(self.lo,self.hi)]
        for a,b,c in self.H:
            def distance(P):
                return a*P[0]+b*P[1]-c
            out=[]
            for x,y in zip(V,V[1:]+V[:1]):
                f,g=distance(x),distance(y)
                if f<=0: out.append(x)
                if f*g<0: out.append(tuple((f*s-g*t)/(f-g) for t,s in zip(x,y)))
            V=list(dict.fromkeys(out))
        assert V and all(self.inside(*p) for p in V)
        return V

    def phase_program(self,pairs,pin=None):
        # Variables are the values of cumulative primitives at phase times.
        # The last phase endpoint equals rho times the initial value.
        # None of the segment inequalities is inserted in this LP.
        n=self.n
        size=len(pairs)*n
        A=[]; b=[]
        def lin(terms,rhs):
            row=[F(0)]*size
            for k,i,v in terms:
                row[k*n+i%n]+=v*(self.rho if i==n else 1)
            A.append(row)
            b.append(F(rhs))
        for k,(L,U) in enumerate(pairs):
            for i,t in enumerate(self.t[:-1]):
                length=self.t[i+1]-t
                lin([(k,i,1)],U*t)
                lin([(k,i,-1)],-L*t)
                lin([(k,i+1,1),(k,i,-1)],self.cap[i]*length)
                lin([(k,i+1,-1),(k,i,1)],-self.base[i]*length)
                if k:
                    lin([(k-1,i+1,1),(k-1,i,-1),(k,i+1,-1),(k,i,1)],0)
            if pin:
                s,y=self.contact(L,U,pin)
                lin([(k,s,1)],y)
                lin([(k,s,-1)],-y)
        x,_=simplex(A,b,[0]*size)
        return x

    def contact(self,L,U,kind):
        # Choose a phase at which a homogeneous interpolation attains L or U.
        low=kind=="lower"
        goal=L if low else U
        candidates=[]
        for i,(B,C,t) in enumerate(zip(self.b,self.c,self.t)):
            f=goal*t
            if C>B and B<=f<=C: candidates.append((f-B)/(C-B))
        for z in [F(0),F(1)]+candidates:
            a=[(b+z*(c-b))/t for b,c,t in zip(self.b,self.c,self.t)]
            if (min(a) if low else max(a))==goal:
                i=a.index(goal)
                return i,goal*self.t[i]
        raise AssertionError("no attainable contact")

    def report(self):
        return {"vertices":self.vertices(),"planes_aL_plus_bU_le_c":self.H,
                "base_primitive":self.b,"cap_primitive":self.c}

def check(params,rng,c,grid):
    R=Rates(**params)
    c["examples"]+=1
    V=R.vertices()
    c["vertices"]+=len(V)
    if len(V)==1:c["point"]+=1
    if len(V)==2:c["segment"]+=1
    for p in V:
        for edge in ["lower","upper"]:
            assert R.phase_program([p],edge) is not None
            c["pinned"]+=1
    cases=set()
    for j in range(grid):
        x,y=sorted([F(rng.randrange(13),12) for _ in range(2)])
        cases.add((R.lo+x*(R.hi-R.lo),R.lo+y*(R.hi-R.lo)))
        a,b=rng.choice(V)
        cases.add((a,b-F(1,997)))
        cases.add((a+F(1,991),b))
    for L,U in cases:
        valid=R.inside(L,U)
        feasible=R.phase_program([(L,U)]) is not None
        # The one-period unpinned test allows slack in edge readings.
        observed=feasible and R.lo<=L<=U<=R.hi
        assert valid==observed,(params,L,U)
        c["interior" if valid else "excluded"]+=1
    # Compare ordered derivatives at three labels in a single program.
    lo=(min(p[0] for p in V),min(p[1] for p in V))
    hi=(max(p[0] for p in V),max(p[1] for p in V))
    mid=rng.choice(V)
    for edge in ["lower","upper"]:
        assert R.phase_program([lo,mid,hi],edge) is not None
        c["ordered"]+=1

def main():
    cli=ArgumentParser()
    cli.add_argument("input",type=Path,nargs="?")
    cli.add_argument("--trials",type=int,default=5)
    cli.add_argument("--grid",type=int,default=3)
    cli.add_argument("--seed",type=int,default=191214)
    cli.add_argument("--exhaust",type=int,default=2)
    cli.add_argument("--largest",type=int,default=6)
    args=cli.parse_args()
    assert __debug__
    if args.input:
        R=Rates(**json.loads(args.input.read_text(),parse_float=F))
        print(json.dumps(R.report(),indent=2,default=str))
        return
    rng=random.Random(args.seed)
    c=Counter()
    example=dict(times=[1,2,3,4],base=[0,1,"1/2"],cap=[0,1,1])
    check(example,rng,c,args.grid)
    assert set(Rates(**example).vertices())=={(F(1,4),F(1,2)),(F(1,4),F(2,3)),(F(1,3),F(2,3))}
    for n in range(1,args.exhaust+1):
        for choices in product([(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)],repeat=n):
            check(dict(times=range(1,n+2),base=[p[0] for p in choices],
                       cap=[p[1] for p in choices]),rng,c,args.grid)
        print("exhaustive",n,dict(c),flush=True)
    for i in range(args.trials):
        n=rng.randrange(1,args.largest+1)
        times=[F(1)]
        for _ in range(n):
            times.append(times[-1]+F(rng.randrange(1,10),rng.randrange(1,6)))
        base=[F(rng.randrange(24),rng.randrange(1,6)) for j in range(n)]
        cap=[b+F(rng.randrange(10),rng.randrange(1,6)) for b in base]
        check(dict(times=times,base=base,cap=cap),rng,c,args.grid)
        if i%10==9:print("random",i+1,dict(c),flush=True)
    print("All checks passed.",dict(c),args)

if __name__=="__main__":
    main()
