"""Exact variation costs for planar dimension curves.
Use positive increasing thresholds and normalized lower & upper readings.
Rationals may be supplied as strings. All LP solutions include checked
dual prices for the constraints. A single curve has a linear-time scan.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import combinations_with_replacement
from argparse import ArgumentParser
import random,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"18-Windows"))
from windows import simplex,dot

def check(x,y):
    assert len(x)==len(y)>0
    assert x[0]>0 and all(a<b for a,b in zip(x,x[1:]))
    assert 0<=y[0]<=y[-1]<=1 and all(a<=b for a,b in zip(y,y[1:]))

def atoms(x):
    for i,t in enumerate(x):
        for s in [F(0)]+x[:i+1]:
            yield (s,t),[F(0) if r<s else min(F(1),r/t) for r in x],F(1,2)/t if s else F(0)
    yield ("infty","infty"),[F(0)]*len(x),F(0)

def scan(x,y,details=False):
    check(x,y)
    n=len(x)
    d=F(0)
    p=y[0]/x[0]
    cost=F(0)
    inventory=[[F(0),p]]
    i0=0
    flow=defaultdict(F)
    prev=F(0);value=F(0)
    for i,(r,f) in enumerate(zip(x,y)):
        h=(y[i+1]-f)/(x[i+1]-r) if i+1<n else F(0)
        new_d=max(d,f-r*h)
        e=f-value-(r-prev)*p
        assert e>=0 and d<=new_d<=f
        cost+=e/(2*r)
        if details:
            if e:inventory.append([r,e/r])
            death=(new_d-d)/r
            while death:
                s,z=inventory[i0]
                used=min(death,z)
                if used:flow[s,r]+=used*r
                death-=used
                inventory[i0][1]-=used
                if used==z:i0+=1
        p=(f-new_d)/r
        d=new_d
        prev=r;value=f
    if not details:return cost
    assert p==0 and d==y[-1] and not any(w for _,w in inventory)
    if d<1:flow["infty","infty"]=1-d
    table=list(atoms(x))
    w=[flow.get(k,F(0)) for k,_,_ in table]
    assert sum(w)==1
    assert sum(a*t for a,(_,_,t) in zip(w,table))==cost
    assert [dot(w,row) for row in zip(*(v for _,v,_ in table))]==y
    return cost,[dict(s=a,t=b,mass=w) for (a,b),w in flow.items()]

def program(x,l,u,pin=None):
    check(x,l);check(x,u)
    assert all(a<=b for a,b in zip(l,u))
    tab=list(atoms(x))
    A=[list(row) for row in zip(*(v for k,v,c in tab))]
    n=len(tab)
    A+=[[-a for a in row] for row in A]
    b=u+[-a for a in l]
    if pin:
        i,mode=pin
        if mode=="low":b[i]=l[i]
        else:b[i+len(l)]=-u[i]
    A.extend([[F(1)]*n,[F(-1)]*n])
    b.extend([F(1),F(-1)])
    c=[-t for k,v,t in tab]
    w,dual=simplex(A,b,c)
    assert w is not None
    return dict(cost=-dot(b,dual),
                mixture=[dict(s=s,t=t,mass=v) for ((s,t),_,_),v in zip(tab,w) if v],
                dual=dual)

def solve(data):
    x=list(map(F,data["thresholds"]))
    if "values" in data:
        y=list(map(F,data["values"]))
        z=program(x,y,y)
        price,w=scan(x,y,True)
        assert price==z["cost"]
        return dict(cost=price,greedy=w,certificate=z)
    l,u=map(lambda k:list(map(F,data[k])),("lower","upper"))
    z=[dict(threshold=x[i],side=s,**program(x,l,u,(i,s))) for i in range(len(x)) for s in ["low","high"]]
    return dict(cost=max(a["cost"] for a in z),certificates=z)

def tests(opt):
    rng=random.Random(opt.seed)
    c=Counter()
    def compare(x,y):
        a,b=scan(x,y,True)
        v=program(x,y,y)["cost"]
        assert a==v,(x,y,a,v)
        c["curves"]+=1
        c["zero_cost"]+=int(not a)
        c["supports"]+=len(b)
    for n in range(1,opt.max_n+1):
        x=[F(j*j) for j in range(1,n+1)]
        for p in combinations_with_replacement(range(opt.den+1),n):
            compare(x,[F(j,opt.den) for j in p])
        print(n,dict(c),flush=True)
    for k in range(opt.trials):
        n=rng.randrange(1,opt.max_n+3)
        x=[];t=F(0)
        for _ in range(n):
            t+=F(rng.randrange(1,31),rng.randrange(1,31))
            x.append(t)
        y=[F(j,100) for j in sorted(rng.randrange(101) for _ in x)]
        compare(x,y)
        if k%10==0:
            w=[F(j,100) for j in sorted(rng.randrange(101) for _ in x)]
            l=list(map(min,y,w));u=list(map(max,y,w))
            z=solve(dict(thresholds=x,lower=l,upper=u))
            assert 0<=z["cost"]<=max(scan(x,l),scan(x,u))
            c["pair_programs"]+=2*n
        if k%100==99:print("random",k+1,dict(c),flush=True)
    print("All checks passed.",dict(c),opt)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("case",type=Path,nargs="?")
    cli.add_argument("--max-n",type=int,default=3)
    cli.add_argument("--den",type=int,default=3)
    cli.add_argument("--trials",type=int,default=10)
    cli.add_argument("--seed",type=int,default=212014)
    opt=cli.parse_args()
    assert __debug__
    if opt.case:print(json.dumps(solve(json.loads(opt.case.read_text(),parse_float=F)),default=str,indent=2))
    else:tests(opt)
