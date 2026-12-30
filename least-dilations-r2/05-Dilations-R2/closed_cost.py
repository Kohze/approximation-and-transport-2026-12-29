"""Exact path tests for the uniform closed-endpoint theorem in draft 5."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import argparse, json


def construct(V,factor):
    d=len(V)
    q=[None]+[i*V[i] for i in range(1,d)]+[F(d)]
    assert all(q[i]>q[i+1] for i in range(1,d))
    assert all(V[i]>=d-i+1 for i in range(2,d))
    D=max(i*(V[i]-1)/(d-i) for i in range(1,d))
    P=[F()]+[F(1)]*d
    hits=[0]*d
    first=[False]*d
    last=1
    total=0
    neutral=0
    rises=0
    runs=[0]*d

    def move(k,h):
        nonlocal last,total
        assert h>0
        if k>last:assert P[last]==P[k]
        if k!=last:
            total+=1
            for i in range(k,last):runs[i]+=1
        last=k
        P[k]+=h
        assert P[1:]==sorted(P[1:])
        t=sum(P)
        prefix=F()
        for i in range(1,d):
            prefix+=P[i]
            w=V[i]*prefix-t
            assert w>=0
            if not w:hits[i]+=1

    def rise(a,b,end):
        nonlocal rises,neutral
        rises+=1
        assert P[a]==P[b]<end
        if a<b and b==d and V[a]==d-a+1:neutral+=1
        for i in range(a,b):
            if not first[i]:
                first[i]=True
                assert (V[i]*sum(P[:i+1])-sum(P))*(d-i)>=(V[i]-1)*(q[i]-q[i+1])
        while P[a]<end:
            t=sum(P)
            h=end-P[a]
            for i in range(a,b):
                h=min(h,(V[i]*sum(P[:i+1])-t)/(2*(b-i)))
            assert h>0
            for k in range(b,a-1,-1):move(k,h)
        assert P[a]==P[b]==end

    for j in range(d-1,-1,-1):
        a=j+1
        assert sum(P)==q[a]
        while (j>0 and sum(P)<q[j]) or (j==0 and P[1]!=P[d]):
            b=a
            while b<d and P[b+1]==P[a]:b+=1
            if j:
                end=P[a]+(q[j]-sum(P))/(b-a+1)
                if b<d:end=min(end,P[b+1])
            else:end=P[b+1]
            rise(a,b,end)
    assert P[1:]==[D]*d
    L=D*factor
    if factor>1:rise(1,d,L)
    assert P[1:]==[L]*d and last==1
    assert min(hits[1:])>=1 and hits[1]==1
    for i in range(1,d):
        b=i*(V[i]-1)
        assert (L-1)*(b-1)<=(q[i]-q[i+1])*(b**runs[i]-1)
    return dict(pieces=total,neutral=neutral,rises=rises)


def examples(d,num,rng):
    for j in range(num):
        V=[None]*d
        Q=F(d)
        for i in range(d-1,0,-1):
            delta=rng.choice([F(1,2**(j%18)),F(1,3),F(1),F(10),F(1,10)])
            floor=F(i*(d-i+1))
            if j%5==1:floor+=F(i,10**3)
            Q=max(floor,Q+delta)
            V[i]=Q/i
        yield V
    for c in [20,200]:
        yield [None,F(c*d)]+[F(2*d*d,i) for i in range(2,d)] if d==3 else (
            [None,F(c*d*d)]+[F(4*d*d,i)-F(i,10) for i in range(2,d)])
    # Force a neutral second cut with a very large first value.
    if d==3:
        for x in [F(2),F(20001,10000),F(3)]:
            yield [None,F(400),x]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:raise SystemExit("Assertions required.")
    rng=Random(62519)
    out=[]
    for d in range(3,13 if opt.full else 6):
        result=dict(d=d,periods=0,pieces=0,neutral=0,rises=0)
        for V in examples(d,35 if opt.full else 4,rng):
            for factor in ([F(1),F(1001,1000),F(64)] if opt.full else [F(1),F(4)]):
                rec=construct(V,factor)
                result["periods"]+=1
                for k,v in rec.items():result[k]+=v
        print(result,flush=True)
        out.append(result)
    if opt.out:opt.out.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
