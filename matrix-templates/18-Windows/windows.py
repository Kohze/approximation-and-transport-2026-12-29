"""Exact rational linear programs for Joint-Windows.tex.

Usage:
    python windows.py --examples
    python windows.py case.json
    python windows.py case.json --out result.json

JSON key conventions: "1-3" denotes [1,3]. Allowed fields per window:
    min   lower frequency >= value
    max   upper frequency <= value
    lower lower frequency == value
    upper upper frequency == value
Use strings for rational numbers such as "1/3". All output weights and
prices are fractions, and every certificate is checked before printing.
"""
from fractions import Fraction as F
import argparse, json, sys
from pathlib import Path

def dot(a,b):
    assert len(a)==len(b)
    return sum((x*y for x,y in zip(a,b) if x and y),F(0))

def verify(A,b,c,v,dual):
    """For max c.x, Ax <= b, x >= 0. None denotes infeasibility."""
    assert len(dual)==len(b)==len(A) and all(t>=0 for t in dual)
    assert all(len(r)==len(c) for r in A)
    L=[dot(column,dual) for column in zip(*A)]
    value=dot(b,dual)
    if v is None:
        assert all(t>=0 for t in L) and value<0
    else:
        assert len(v)==len(c) and all(t>=0 for t in v)
        assert all(dot(row,v)<=a for row,a in zip(A,b))
        assert all(t>=s for t,s in zip(L,c))
        assert value==dot(c,v)
    return value

def simplex(A,b,c):
    """Two-phase primal simplex with Bland pivoting and original slack prices."""
    n=len(c)
    m=len(A)
    limit=m+n
    aux=sum(z<0 for z in b)
    N=limit+aux
    M=[]
    basis=[]
    a=limit
    for i,(row,rhs) in enumerate(zip(A,b)):
        sign=F(-1 if rhs<0 else 1)
        r=[sign*t for t in row]+[F(0)]*(m+aux)+[sign*rhs]
        r[n+i]=sign
        if rhs<0:
            basis.append(a)
            r[a]=F(1)
            a+=1
        else:
            basis.append(n+i)
        M.append(r)

    def elim(r,p,t):
        if not t: return r
        return [v-t*w if w else v for v,w in zip(r,p)]

    def pivot(i,j):
        t=M[i][j]
        p=[v/t for v in M[i]]
        for k,r in enumerate(M):
            if k!=i: M[k]=elim(r,p,r[j])
        M[i]=p
        basis[i]=j
        return p

    def phase(target,available):
        z=list(map(F,target))+[F(0)]
        for i,j in enumerate(basis):
            z=elim(z,M[i],z[j])
        while True:
            col=next((k for k in range(available) if z[k]>0),None)
            if col is None: return [-p for p in z[n:n+m]]
            step=min(((r[-1]/r[col],basis[i],i) for i,r in enumerate(M)
                      if r[col]>0),default=None)
            if step is None: raise ArithmeticError("unbounded program")
            p=pivot(step[-1],col)
            z=elim(z,p,z[col])

    if aux:
        y=phase([0]*limit+[-1]*aux,N)
        if dot(b,y)<0:
            verify(A,b,c,None,y)
            return None,y
        # Discard artificial columns. An artificial basic variable at zero
        # can pivot out on either sign. A zero row stays at zero forever.
        for i in range(m):
            if basis[i]>=limit:
                assert M[i][-1]==0
                j=next((j for j in range(limit) if M[i][j]),None)
                if j is not None: pivot(i,j)
    y=phase(list(c)+[0]*(m+aux),limit)
    x=[F(0)]*n
    for i,j in enumerate(basis):
        if j<n: x[j]=M[i][-1]
    verify(A,b,c,x,y)
    return x,y

def states(m,n):
    d=m+n
    mu=F(m,d)
    return {(a,b):mu*(1-mu)*(a*(d-a)+(b-a)*(d-b))+(mu*a%1)*(1-mu*a%1)
            for a in range(1,d) for b in range(a,d) if m*(b-a)%d==0}

def name(t):
    return str(t[0])+"-"+str(t[1])

def parse(data):
    m=data["m"]
    n=data["n"]
    if not all(type(v) is int and v>0 for v in (m,n)): raise ValueError("matrix size")
    W={}
    for s,opts in data["windows"].items():
        a,b=map(int,s.split("-"))
        if not 1<=a<=b<m+n or (a,b) in W: raise ValueError(s)
        if not set(opts)<={"lower","upper","min","max"}: raise ValueError(s)
        if "lower" in opts and "min" in opts or "upper" in opts and "max" in opts:
            raise ValueError("use one lower and one upper field")
        L=F(str(opts.get("lower",opts.get("min",0))))
        U=F(str(opts.get("upper",opts.get("max",1))))
        if not 0<=L<=U<=1: raise ValueError("invalid frequency bounds")
        W[a,b]=(L,U,"lower" in opts,"upper" in opts)
    return m,n,W

def programs(m,n,W):
    weights=states(m,n)
    rows=[("mass",[1]*len(weights),F(1))]
    faces={}
    for I,(L,U,low,high) in W.items():
        a,b=I
        u=[int(a<=i<=j<=b) for i,j in weights]
        v=[-z for z in u]
        if L>0: rows.append(("min "+name(I),v,-L))
        if U<1: rows.append(("max "+name(I),u,U))
        if low: faces["lower "+name(I)]=(u,L)
        if high: faces["upper "+name(I)]=(v,-U)
    yield "base",weights,rows
    for f,(r,t) in faces.items():
        yield f,weights,rows+[("face "+f,r,t)]

def solve(data):
    m,n,W=parse(data)
    certs={}
    costs=[]
    for tag,weights,rows in programs(m,n,W):
        lab,A,b=zip(*rows)
        c=[-w for w in weights.values()]
        x,y=simplex(A,b,c)
        z=verify(A,b,c,x,y)
        certs[tag]={"dual":{k:str(t) for k,t in zip(lab,y) if t}}
        if x is None:
            certs[tag]["contradiction"]=str(z)
            return {"feasible":False,"empty":tag,"certificates":certs}
        certs[tag]["state_masses"]={name(J):str(t) for J,t in zip(weights,x) if t}
        certs[tag]["cost"]=str(-z)
        costs.append(-z)
    return {"feasible":True,"hausdorff":str(m*n-max(costs)),"packing":str(m*n-costs[0]),
            "certificates":certs}

def audit(data,result):
    m,n,W=parse(data)
    costs=[]
    for tag,weights,rows in programs(m,n,W):
        entry=result["certificates"][tag]
        lab,A,b=zip(*rows)
        y=[F(entry["dual"].get(k,"0")) for k in lab]
        assert set(entry["dual"])<=set(lab)
        c=[-w for w in weights.values()]
        if "contradiction" in entry:
            assert not result["feasible"] and tag==result["empty"]
            assert F(entry["contradiction"])==verify(A,b,c,None,y)
            return
        assert set(entry["state_masses"])<={name(J) for J in weights}
        v=[F(entry["state_masses"].get(name(J),"0")) for J in weights]
        val=verify(A,b,c,v,y)
        assert val==-F(entry["cost"])
        costs.append(-val)
    assert result["feasible"]
    assert F(result["hausdorff"])==m*n-max(costs)
    assert F(result["packing"])==m*n-costs[0]

def examples():
    yield {"m":1,"n":3,"windows":{
        name((a,b)):{"lower":int(a==1 and b>=2)}
        for a in range(1,4) for b in range(a,4)}}
    for m in (2,1):
        yield {"m":m,"n":4-m,"windows":{
            name((a,b)):{"lower":int((a,b)==(1,3)),"upper":int((a,b)==(1,3))}
            for a in range(1,4) for b in range(a,4)}}
    yield {"m":3,"n":3,"windows":{
        "1-3":{"min":"1/3"},"2-4":{"upper":"2/3"},"3-5":{"lower":"2/5"}}}

if __name__=="__main__":
    if not __debug__: sys.exit("Run without -O")
    cli=argparse.ArgumentParser()
    cli.add_argument("case",nargs="?",type=Path)
    cli.add_argument("--examples",action="store_true")
    cli.add_argument("--out",type=Path)
    args=cli.parse_args()
    if bool(args.case)==args.examples: cli.error("specify a case file or --examples")
    inputs=examples() if args.examples else [json.loads(args.case.read_text(encoding="utf-8"),parse_float=str)]
    out=[]
    for case in inputs:
        ans=solve(case)
        audit(case,ans)
        out.append({"input":case,"result":ans})
    s=json.dumps(out if args.examples else out[0],indent=2)
    if args.out: args.out.write_text(s+"\n",encoding="utf-8")
    else: print(s)
