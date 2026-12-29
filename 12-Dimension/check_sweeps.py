"""An integer dynamic program for all legal tied-block rises.
The recursion and the interval optimizer have no common transitions.
"""
import argparse
from itertools import combinations_with_replacement
from functools import lru_cache
from math import comb
from time import perf_counter


def formula(a,b):
    return sum((len(a)-1-i)*(y-x) for i,(x,y) in enumerate(zip(a,b)))+sum(
        max(0,y-a[j]) for i,y in enumerate(b) for j in range(i+1,len(b)))


def sweep(a,b):
    intervals=[(x,y) for x,y in zip(a,b) if x<y]
    groups=[]
    for x,y in intervals:
        if not groups or groups[-1][1]<x: groups.append([x,y])
        else: groups[-1][1]=y
    z=list(a)
    start=None
    last=max(b)
    value=steps=0
    for lo,hi in groups[::-1]:
        stops=sorted({t for pair in intervals for t in pair if lo<=t<=hi})
        for l,r in zip(stops,stops[1:]):
            cells=[j for j in range(len(a)) if a[j]<=l<r<=b[j]]
            i,k=cells[0],cells[-1]
            assert cells==list(range(i,k+1))
            assert all(z[j]==l for j in cells) and l<=last
            if start is None: start=l
            z[i:k+1]=[r]*len(cells)
            assert z==sorted(z)
            last=r
            steps+=1
            value+=(len(a)-1-i)*len(cells)*(r-l)
    assert tuple(z)==b and steps<=2*len(a)-1
    return value,start,last


def check(d,H):
    pairs=paths=cells=branches=0
    for b in combinations_with_replacement(range(H+1),d):
        @lru_cache(None)
        def dp(x,guard):
            nonlocal branches
            if x==b: return (0,10**6,-1,1)
            opt,minfirst,maxlast,count=-1,10**6,-1,0
            for i,t in enumerate(x):
                if t>guard: break
                for j in range(i,d):
                    if x[j]!=t or b[j]<=t: break
                    if j+1<d and x[j+1]==t: continue
                    v=x[:i]+(t+1,)*(j-i+1)+x[j+1:]
                    r,_,last,ways=dp(v,t+1)
                    branches+=1
                    if r<0: continue
                    opt=max(opt,r+(d-i-1)*(j-i+1))
                    minfirst=min(t,minfirst)
                    maxlast=max(last if v!=b else t+1,maxlast)
                    count+=ways
            return opt,minfirst,maxlast,count
        for a in combinations_with_replacement(range(b[-1]+1),d):
            if a==b or any(x>y for x,y in zip(a,b)): continue
            v,lo,hi,n=dp(a,H)
            w,first,last=sweep(a,b)
            assert n>0 and w==v==formula(a,b)
            assert first==lo and last==hi
            paths+=n
            pairs+=1
        cells+=dp.cache_info().currsize
        dp.cache_clear()
    assert pairs==comb(H+d,d)*comb(H+d+1,d)//(d+1)-comb(H+d,d)
    return pairs,paths,cells,branches


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--side",type=int,default=12)
    args=cli.parse_args()
    total=[0]*4
    for d in range(2,args.side):
        H=args.side-d
        result=check(d,H)
        print("d",d,"max height",H,*result,flush=True)
        total=list(map(sum,zip(total,result)))
    print("totals for distinct endpoint pairs, legal words, DP states, transitions")
    print(*total)
