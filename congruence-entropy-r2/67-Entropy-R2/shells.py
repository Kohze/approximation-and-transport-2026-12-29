"""Exact shell counts and conditional projection checks.
Count the projective transfer kernel via determinant-one matrices, then
predict its correlation against a test function by tensor differences.
"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import argparse, json


def valuation_factors(n):
    p=2
    while n>1:
        if n%p:
            p+=1
            continue
        k=0
        while n%p==0:
            n//=p
            k+=1
        yield p,k


def eigen(d,q):
    b=F(1)
    for p,k in valuation_factors(d):
        if q%p**k==0:
            continue
        if q%p**(k-1):
            return F(0)
        b*=F(-1,p if k==1 else p-1)
    return b


def quotient(m):
    units=[a for a in range(m) if gcd(a,m)==1]
    return {(a,b):min((a*j%m,b*j%m) for j in units)
            for a,b in product(range(m),repeat=2) if gcd(a,b,m)==1}


def components(m,reps,f):
    norm={}
    for d in range(1,m+1):
        if m%d:
            continue
        t=quotient(d)
        byclass=Counter()
        for i,(p,q) in enumerate(reps):
            byclass[t[p%d,q%d]]+=f[i]
        n=len(f)
        power=F(len(byclass)*sum(v*v for v in byclass.values()),n*n)
        norm[d]=power-sum(y for x,y in norm.items() if d%x==0)
        assert norm[d]>=0
    return norm


def check(m):
    table=quotient(m)
    reps=sorted(set(table.values()))
    pos={r:i for i,r in enumerate(reps)}
    n=len(reps)
    index=[-1]*(m*m)
    for (a,b),c in table.items():
        index[m*a+b]=pos[c]
    groups=[]
    for b,d in table:
        line=index[m*b+d]
        for a in range(m):
            for c in range(m):
                if (a*d-b*c)%m==1:
                    groups.append((a,b,c,d,line))
    assert len(groups)==len(table)*m
    f=[(7*i*i+23*i+5)%103-51 for i in range(n)]
    norm=components(m,reps,f)
    counts=Counter()
    for q in range(1,2*m+1):
        units=[i for i in range(q) if gcd(i,q)==1]
        pairs=[0]*(n*n)
        for a,b,c,d,line in groups:
            offset=n*line
            a=a*q
            c=c*q
            for t in units:
                j=index[((a-b*t)%m)*m+(c-d*t)%m]
                assert j>=0
                pairs[offset+j]+=1
        total=len(groups)*len(units)
        counts["pair_samples"]+=total
        assert sum(pairs)==total
        nz=set(pairs)-{0}
        assert len(nz)==1
        value=0
        for i,(a,b) in enumerate(reps):
            for j,(c,d) in enumerate(reps):
                num=pairs[i*n+j]
                assert (num>0)==(gcd(a*d-b*c,m)==gcd(q,m))
                value+=num*f[i]*f[j]
        assert F(value,total)==sum(weight*eigen(d,q) for d,weight in norm.items())
        counts["correlations"]+=1
        counts["ordered_cells"]+=n*n
    return dict(m=m,n=n,group=len(groups),**counts)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--workers",type=int,default=3)
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    cases=list(range(2,31))+[32,36,40,42,45,48,60] if opt.full else [2,3,4,6,8,12]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        out=[]
        for entry in pool.map(check,cases):
            print(entry,flush=True)
            out.append(entry)
    if opt.out:
        opt.out.write_text(json.dumps(out,sort_keys=True,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
