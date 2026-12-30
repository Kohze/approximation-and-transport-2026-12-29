"""Sampled height graph with exact rational arithmetic.

All time nodes are one mesh unit apart. Heights in the input are already
divided by the mesh size. Weights are centered by subtracting their mean.
The final two samples supply the lookahead for the last scored stage.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

def center(w):
    a=F(sum(w),len(w))
    return tuple(sorted(x-a for x in w))

def diff(a,b):
    v=list(a)
    for x in b:v.remove(x)
    return tuple(v)

def below(a,b):
    return len(a)==len(b) and all(x<=y for x,y in zip(a,b))

def score(word):
    return sum(max(0,x-y) for j,y in enumerate(word) for x in word[:j])

def obstruction(w):
    # Disjoint by occurrence. A and B consist of indices here.
    n=len(w)
    for k in range(2,(n-1)//2+1):
        for A in combinations(range(n),k):
            x=[w[i] for i in A]
            for B in combinations([i for i in range(n) if i not in A],k):
                if A>=B:continue
                y=[w[i] for i in B]
                if sum(x)!=sum(y):continue
                for i,z in enumerate(w):
                    if i in A or i in B:continue
                    a=sum(abs(t-z) for t in x)
                    b=sum(abs(t-z) for t in y)
                    if a!=b:return dict(A=x,B=y,z=z,values=[a,b])
    return None

@lru_cache(maxsize=16384)
def flags(w,ranks):
    def rec(E,U,word,i,path):
        if i==len(ranks):
            yield path,word+U[::-1]
            return
        j=ranks[i]
        for C in sorted(set(combinations(U,j-len(E)))):
            T=tuple(sorted(E+C))
            yield from rec(T,diff(U,C),word+C[::-1],i+1,path+((j,T),))
    return tuple((v,score(a)) for v,a in rec((),w,(),0,()))

@lru_cache(maxsize=262144)
def transition(a,b):
    B=dict(b)
    return all(j not in B or below(v,B[j]) for j,v in a)

def samples(data):
    w=center(list(map(F,data["weights"])))
    assert len(set(w))>1
    n=len(w)
    if "nodes" in data:
        rows=[tuple(map(F,v)) for v in data["nodes"]]
    else:
        cut=int(data["cut"])
        assert 0<cut<n
        t=F(0);Z=[t]
        for cycles in data["runs"]:
            length,p=cycles
            for _ in range(length):
                t+=F(p)
                Z.append(t)
        rows=[(x/cut,)*cut+(-x/(n-cut),)*(n-cut) for x in Z]
    assert len(rows)>=3
    assert all(len(v)==n and sum(v)==0 and sorted(v)==list(v) for v in rows)
    return w,rows

def graph(w,rows):
    n=len(w);K=len(rows)-2
    M=max(F(1),max(map(abs,w)))
    S=[sorted(set(sum(t) for t in combinations(w,j))) for j in range(n)]
    eps=min([F(1,2)]+[(b-a)/5 for s in S for a,b in zip(s,s[1:])])
    active=[tuple(j for j in range(1,n) if p[j]-p[j-1]>10*M) for p in rows[:-1]]
    Fp=[[sum(v[:j]) for v in rows] for j in range(n)]
    for j in range(1,n):
        y=Fp[j]
        k=0
        while k<K:
            if j not in active[k]:
                k+=1
                continue
            a=k
            while k<K and j in active[k]:k+=1
            intercepts=[(p,min(y[h]-h*p for h in range(a,k+1))) for p in S[j]]
            for i in range(a,k+1):
                best=max(p*i+t for p,t in intercepts)
                if best<y[i]-eps:
                    return None,dict(failure="minorant",rank=j,run=[a,k-1],
                        sample=i,defect=y[i]-best,epsilon=eps)
    levels=[]
    for k in range(K):
        opt=[]
        for flag,price in flags(w,active[k]):
            for j,E in flag:
                p=sum(E);y=Fp[j]
                if p<y[k+1]-y[k]-eps:break
                if j in active[k+1] and p>y[k+2]-y[k+1]+eps:break
            else:
                opt.append((flag,price))
        levels.append(opt)
    return levels,dict(epsilon=eps,max_width=max(map(len,levels)),stages=K)

def finite(levels,A):
    # For each state keep nondominated pairs of total and worst prefix.
    assert 1<=A<=len(levels)
    bound=max([F(0)]+[z for row in levels for v,z in row])
    prev={():[(F(0),bound,None)]}
    count=0
    for i,layer in enumerate(levels,1):
        curr={}
        for E,p in layer:
            pool={}
            for last,opts in prev.items():
                if not transition(last,E):continue
                for a,b,w in opts:
                    x=a+p
                    y=b if i<A else min(b,x/i)
                    if x not in pool or y>pool[x][0]:
                        pool[x]=y,(E,p,w)
            keep=[]
            for x in sorted(pool,reverse=True):
                y,w=pool[x]
                if not keep or y>keep[-1][1]:
                    keep.append((x,y,w))
            if keep:curr[E]=keep
            count+=len(keep)
        if not curr:return None,dict(failure="path",stage=i-1)
        prev=curr
    x,y,path=max((v for a in prev.values() for v in a),key=lambda q:q[1])
    stages=[]
    while path:
        E,p,path=path
        stages.append((E,p))
    stages.reverse()
    total=F(0);v=bound
    proof=[]
    for i,(flag,p) in enumerate(stages,1):
        assert (flag,p) in levels[i-1]
        assert i==1 or transition(stages[i-2][0],flag)
        total+=p
        if i>=A:v=min(v,total/i)
        if proof and proof[-1]["flag"]==flag:
            proof[-1]["count"]+=1
        else:proof.append(dict(flag=flag,score=p,count=1))
    assert x==total and v==y
    return y,dict(witness=proof,retained=count)

def solve(data):
    w,rows=samples(data)
    levels,info=graph(w,rows)
    if levels is None:return info
    v,out=finite(levels,int(data.get("start",len(levels))))
    return dict(info,**out,value=v)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("case",type=Path)
    args=cli.parse_args()
    assert __debug__
    data=json.loads(args.case.read_text(),parse_float=F)
    print(json.dumps(solve(data),indent=2,default=str))
