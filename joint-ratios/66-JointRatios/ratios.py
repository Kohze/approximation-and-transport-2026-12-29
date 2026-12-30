"""Finite projective ratio checks with exact rational arithmetic."""
from fractions import Fraction as F
import argparse, json
from itertools import product
from math import gcd
from pathlib import Path
from functools import lru_cache


@lru_cache(maxsize=256)
def classes(m):
    units=[a for a in range(m) if gcd(a,m)==1]
    result={}
    for p,q in product(range(m),repeat=2):
        if gcd(p,q,m)==1:
            result[p,q]=min((p*u%m,q*u%m) for u in units)
    return result


def weight(A,col):
    a,b,c,d=A
    p,q=col
    det=abs(a*d-b*c)
    r=gcd(a*p+b*q,c*p+d*q,det)
    return F(r*r,det)


def projective(m):
    table=classes(m)
    reps=sorted(set(table.values()))
    ct=0
    count=0
    for d in range(1,m+1):
        if m%d:
            continue
        target=classes(d)
        fibers={c:0 for c in set(target.values())}
        for p,q in reps:
            fibers[target[p%d,q%d]]+=1
        assert min(fibers.values())>0 and len(set(fibers.values()))==1
        ct+=1
        for c in set(target.values()):
            # Primitive integer lift of a linear form vanishing on c.
            p,q=c
            a,b=q,-p
            if not a:
                a=d
            while gcd(a,b)!=1:
                if not b:
                    b=d
                else:
                    b+=d
            # Find ad-bc=1, then multiply the second row by d.
            v=pow(a,-1,abs(b)) if abs(b)>1 else 0
            u=(a*v-1)//b if b else 0
            if not b:
                v=1
            A=(a,b,d*u,d*v)
            assert A[0]*A[3]-A[1]*A[2]==d
            vals={col: weight(A,col) for col in reps}
            assert max(vals.values())==d and min(vals.values())==F(1,d)
            assert all((val==d)==(target[p%d,q%d]==c) for (p,q),val in vals.items())
            count+=len(vals)
    return dict(m=m,classes=len(reps),quotients=ct,kernel_checks=count)


def joint(W,b):
    return tuple(max(t*a for t,a in zip(row,b)) for row in W)


def largest(W,v):
    return tuple(min(x/t for x,t in zip(v,col)) for col in zip(*W))


def grid(p):
    reps=sorted(set(classes(p).values()))
    mats=[(1,0,0,1),(p,0,0,1)]+[(1,-a,0,p) for a in range(p)]
    W=[[weight(A,c) for c in reps] for A in mats]
    assert all(row.count(p)==1 and row.count(F(1,p))==p for row in W[1:])
    vals=(F(1,p),F(1),F(p))
    total=ok=0
    for x in product(vals,repeat=p+1):
        v=(F(1),)+x
        b=largest(W,v)
        check=joint(W,b)==v
        assert check==(max(x)==p)
        total+=1
        ok+=check
    assert ok==total-2**(p+1)
    return dict(p=p,total=total,feasible=ok)


def brute(m):
    # Complete, independently enumerated input grids and finite observation masks.
    reps=sorted(set(classes(m).values()))
    mats=[(1,0,0,1),(m,0,0,1),(1,0,0,m),(1,-1,0,m),(1,1,0,m)]
    W=[[weight(A,c) for c in reps] for A in mats]
    count=0
    for b in product((F(1,5),F(1,2),F(1)),repeat=len(reps)):
        if max(b)!=1:
            continue
        v=joint(W,b)
        c=largest(W,v)
        assert all(t<=s for t,s in zip(b,c))
        assert joint(W,c)==v
        count+=1
    return dict(m=m,profiles=count)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    data={}
    data["classes"]=[projective(m) for m in range(1,97 if opt.full else 10)]
    print("class checks passed",flush=True)
    data["grids"]=[grid(p) for p in ([2,3,5,7,11] if opt.full else [2,3])]
    print("prime examples passed",flush=True)
    data["input"]=[brute(m) for m in ([2,3,4,5,6,7,9] if opt.full else [2,3])]
    raw=json.dumps(data,indent=2,sort_keys=True)+"\n"
    if opt.out:
        opt.out.write_text(raw,encoding="utf-8")
    print(raw)


if __name__=="__main__":
    main()
