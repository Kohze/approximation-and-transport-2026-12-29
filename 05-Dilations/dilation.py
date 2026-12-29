"""Least dilation on the Dirichlet fibre via quantifier-free linear real arithmetic.

Run from anywhere. Requires z3-solver. With --decision L, answer a single
rational feasibility question. Otherwise compute the infimum, then check it
independently for attainment. All extraction and reconstruction use fractions.
"""
from pathlib import Path
import argparse, sys
from fractions import Fraction as F
from collections import Counter
import json

local=Path(__file__).resolve().parents[1]/"build"/"local-z3"
if local.exists(): sys.path.insert(0,str(local))
import z3 as z

V6=tuple(map(F,["9","530/141","5/2","1590/953","33/25"]))

def valid(V):
    d=len(V)+1
    if not all(i*v>d for i,v in enumerate(V,1)):return False
    for i,(u,v) in enumerate(zip(V,V[1:]),1):
        if not (i*u>(i+1)*v and 1/v<1/u+(1-1/u)/(d-i)):
            return False
    return True

def number(f):
    return z.RealVal(str(f))

def value(r):
    assert z.is_rational_value(r),r
    return F(r.numerator_as_long(),r.denominator_as_long())

def problem(V,order=None):
    """d-1 sorted intermediate states. More than one cut may touch at one state."""
    d=len(V)+1
    L=z.Real("L")
    bounds=[i*(v-1)/(d-i) for i,v in enumerate(V,1)]
    prod=F(1)
    for b in bounds:prod*=b
    formulas=[L>=number(max(bounds))]
    rows=[[z.RealVal(1)]*d]+[[z.Real("x%d_%d"%(j,i)) for i in range(d)]
                            for j in range(1,d)]+[[L]*d]
    def slacks(x):
        return [None]+[v.numerator*sum(x[:i])-v.denominator*sum(x)
                       for i,v in enumerate(V,1)]
    slack=[slacks(row) for row in rows]
    for j in range(1,d):
        formulas.extend(a<=b for a,b in zip(rows[j],rows[j][1:]))
        formulas.extend(s>=0 for s in slack[j][1:])
        formulas.append(z.Or([s==0 for s in slack[j][1:]]))
    if order:
        assert sorted(order)==list(range(1,d))
        formulas.extend(slack[j][i]==0 for j,i in enumerate(order,1))
    else:
        formulas.extend(z.Or([slack[j][i]==0 for j in range(1,d)]) for i in range(1,d))
    for j,(x,y) in enumerate(zip(rows,rows[1:])):
        formulas.extend(a<=b for a,b in zip(x,y))
        # Gap at k means the first k entries must wait for the remaining d-k.
        gaps=[z.BoolVal(True)]+[y[k-1]<x[k] for k in range(1,d)]+[z.BoolVal(True)]
        borders=[slack[j+1]]+[slacks(x[:k]+y[k:]) for k in range(1,d)]+[slack[j]]
        for k in range(1,d):
            formulas.append(z.Implies(gaps[k],z.And([s>=0 for s in borders[k][1:]])))
        # A component has indices a,...,b inclusive (zero based).
        for a in range(d-1):
            for b in range(a+1,d):
                cond=z.And(gaps[a],gaps[b+1],y[b]>x[a],
                           *[z.Not(gaps[k]) for k in range(a+1,b+1)])
                clauses=[]
                for i in range(a+1,b+1):
                    clauses.append(z.Or(x[a]<x[i],borders[b+1][i]>0))
                    clauses.append(z.Or(y[i-1]<y[b],borders[a][i]>0))
                formulas.append(z.Implies(cond,z.And(clauses)))
    return formulas,rows,L,prod

def model_at(formulas,rows,L,goal,timeout=0):
    s=z.SolverFor("QF_LRA")
    if timeout:s.set(timeout=timeout)
    s.add(*formulas,L==number(goal))
    a=s.check()
    if a==z.unknown:raise RuntimeError(s.reason_unknown())
    if a==z.unsat:return None
    m=s.model()
    return [tuple(value(m.eval(v)) for v in x) for x in rows]

def optimum(V,timeout=0,order=None):
    if not valid(V):return None
    formulas,rows,L,prod=problem(V,order)
    if not order:
        d=len(V)+1
        lower=max(i*(v-1)/(d-i) for i,v in enumerate(V,1))
        w=model_at(formulas,rows,L,lower,timeout)
        if w is not None:return lower,w,(formulas,rows,L)
    o=z.Optimize()
    if timeout:o.set(timeout=timeout)
    o.add(*formulas)
    if not order:o.add(L<=number(prod))
    obj=o.minimize(L)
    ans=o.check()
    if ans==z.unknown:raise RuntimeError(o.reason_unknown())
    if ans==z.unsat:
        if order:return None
        raise AssertionError("strict transference gives an explicit realization")
    parts=obj.lower_values()
    assert str(parts[0])=="0"
    goal=F(str(parts[1]))
    s=z.SolverFor("QF_LRA")
    if timeout:s.set(timeout=timeout)
    s.add(*formulas,L<number(goal))
    if s.check()!=z.unsat:raise RuntimeError("infimum not confirmed")
    witness=model_at(formulas,rows,L,goal,timeout)
    return goal,witness,(formulas,rows,L)

def slack(x,V):
    p=F(0)
    q=sum(x)
    w=[None]
    for v,a in zip(V,x):
        p+=a
        w.append(p*v-q)
    return w

def canonical(x,y):
    """Yield (first, last, common final value), zero-based inclusive."""
    d=len(x)
    assert all(a<=b for a,b in zip(x,y))
    gaps=[0]+[k for k in range(1,d) if y[k-1]<x[k]]+[d]
    for a,r in reversed(list(zip(gaps,gaps[1:]))):
        levels=sorted(set(x[a:r]+y[a:r]))
        for s,t in zip(levels,levels[1:]):
            moving=[j for j in range(a,r) if x[j]<=s and y[j]>=t]
            assert moving==list(range(moving[0],moving[-1]+1))
            yield moving[0],moving[-1],t

def path(V,rows,limit=500000):
    """Construct and independently validate an ordinary period."""
    d=len(V)+1
    assert rows[0]==(F(1),)*d and rows[-1]==(rows[-1][0],)*d
    cur=list(rows[0])
    prev=0
    contacts=set()
    n=0
    for x,y in zip(rows,rows[1:]):
        assert tuple(cur)==x
        for a,b,t in canonical(x,y):
            while cur[a]<t:
                assert cur[a]==cur[b]
                room=slack(cur,V)
                h=min([t-cur[a]]+[room[i]/(b+1-i) for i in range(a+1,b+1)])
                assert h>0
                if h<t-cur[a]:
                    # Control denominator growth in long geometric runs.
                    k=h.numerator.bit_length()-h.denominator.bit_length()
                    dyadic=F(2)**k
                    h=dyadic if dyadic<=h else dyadic/2
                for j in range(b,a-1,-1):
                    assert prev>=j or cur[prev]==cur[j]
                    cur[j]+=h
                    assert cur==sorted(cur)
                    new=slack(cur,V)
                    assert min(new[1:])>=0
                    contacts.update(i for i,s in enumerate(new) if s==0)
                    prev=j
                    n+=1
                    if n>limit:raise RuntimeError("increase path limit")
                    yield (j+1,cur[j])
        assert tuple(cur)==y
    assert contacts==set(range(1,d))

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("V",type=F,nargs="*",help="ordinary data in prefix order, e.g. 5 2")
    cli.add_argument("--decision",type=F,help="test a given dilation only")
    cli.add_argument("--out",type=Path,help="write a period as [moving index, new value] pairs")
    cli.add_argument("--timeout",type=int,default=0,help="milliseconds per solver check, 0 for no limit")
    cli.add_argument("--direct",action="store_true",help="use explicit formulas in dimensions 2 through 6 when available")
    opt=cli.parse_args()
    V=tuple(opt.V) or V6
    print("Z3",z.get_version_string(),"V",*[str(v) for v in V])
    if not valid(V):
        print("No dilations. Failed strict inequalities.")
        return
    from direct import classification,descending
    known=classification(V) if opt.direct and len(V)<=5 else None
    if known is not None:
        lower,included=known
        print("Explicit infimum",lower,"attained",included)
        goal=opt.decision
        if goal is None:goal=lower if included else lower+F(1,10000)
        if goal<lower or (goal==lower and not included):
            print("Dilation",goal,"feasible",False)
            return
        if len(V)==1 and goal>lower:
            f,x,L,_=problem(V)
            rows=model_at(f,x,L,goal,opt.timeout)
        else:rows=descending(V,goal)
        assert rows is not None
    elif opt.decision is not None:
        goal=opt.decision
        f,x,L,_=problem(V)
        rows=model_at(f,x,L,goal,opt.timeout)
        print("Dilation",goal,"feasible",rows is not None)
        if rows is None:return
    else:
        goal,rows,(f,x,L)=optimum(V,opt.timeout)
        print("Infimum",goal,"attained",rows is not None)
        if rows is None:
            goal+=F(1,10000)
            rows=model_at(f,x,L,goal,opt.timeout)
            assert rows is not None
    steps=list(path(V,rows))
    print("Verified period at",goal,"with",len(steps),"moves")
    if opt.out:
        data={"V":list(map(str,V)),"L":str(goal),"steps":[[i,str(t)] for i,t in steps]}
        opt.out.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":main()
