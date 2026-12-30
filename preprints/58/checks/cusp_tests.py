"""Exact finite stress tests for the two-arm proof in draft 58.

Usage: python cusp_tests.py [--full]
All decisions use integers or fractions, apart from printing the runtime.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from random import Random
from itertools import product
from pathlib import Path
import json,time,sys
rng=Random(5864)

@lru_cache(maxsize=125000)
def q(w):
    a,b=1,0
    for d in w:a,b=a*d+b,a
    return a
@lru_cache(maxsize=125000)
def ends(w):
    a,b,c,d=0,1,1,1
    for x in reversed(w):
        a,b,c,d=b,a+x*b,d,c+x*d
    assert b==q(w)
    return tuple(sorted((F(a,b),F(c,d))))
def levels(w,j):
    a,b=ends(w[:j][::-1]);c,d=ends(w[j+1:])
    return w[j]+a+c,w[j]+b+d
def first(w,X):
    p,q0=1,0
    for i,d in enumerate(w):
        p,q0=d*p+q0,p
        if p>=X:return i+1
    return 0
def robust(w,A):
    return all(d+2<=A or levels(w,j)[1]<=A for j,d in enumerate(w))

def word(A,B,M,X):
    # Some free words include the largest possible digits, testing robustness.
    while True:
        u=tuple(rng.randint(1,M-1) for _ in range(rng.randrange(1,18)))
        if robust(u,A):break
    while True:
        w=()
        while q(w)<X:w=w+(rng.randint(1,M-1),)
        if robust(w,A) and q(w)<5*X:break
    assert first(w,X)==len(w)
    for a,b in [(2,4),(4,2)]:
        v=(a,)+w[::-1]+(2,M-1,1,1)+w+(b,)
        j=2+len(w)
        low,high=levels(v,j)
        if A<low<=high<B:break
    else:raise AssertionError((A,B,w))
    return u,v,len(w)
def parse(A,B,M,X,num):
    parts=[word(A,B,M,X) for _ in range(num)]
    s=sum((u+v for u,v,_ in parts),())
    cuts=[];begin=0;tests=0;out=[]
    for j,d in enumerate(s):
        if d+2<=A:continue
        low,high=levels(s,j);tests+=1
        assert high<=B
        if high<=A:continue
        assert low>A and d==M-1
        assert s[j+1:j+3]==(1,1)
        n=first(s[j+3:],X)
        assert n
        i=j-n-2;end=j+n+4
        assert i>begin and end<=len(s)
        out.append((s[begin:i],s[i:end],n))
        begin=end;cuts.append(j)
    assert begin==len(s) and parts==out
    return len(s),len(parts),tests

def boundary(A,B,X,w,counts):
    L=len(w)
    i=next((i for i in range(L) if w[i]+2>A and levels(w,i)[0]>A),-1)
    if i<0:return
    if any(w[k]+2>B and levels(w,k)[0]>B for k in range(L)):return
    left=w[:i][::-1];right=w[i+1:]
    l=first(left,X);r=first(right,X)
    if not l or not r:
        j=min(i,L-i-1)
        u=left[:j];v=right[:j]
        counts['short']+=1
    else:
        u=left[:l];v=right[:r]
        counts['stopped']+=1
    low,high=ends(u);low2,high2=ends(v)
    assert low+low2+w[i]<=B and high+high2+w[i]>A
    h=B-A
    if not l or not r:
        assert max(high-low,high2-low2)>=h/8
    else:
        assert max(high-low,high2-low2)<=h/4
    if all(w[j]+2<=B or levels(w,j)[1]<=B for j in range(L)):
        counts['robust_B']+=1

def short_overlap(depth,alphabet,h):
    intervals=sorted(ends(w) for w in product(range(1,alphabet+1),repeat=depth))
    assert all(x[1]<=y[0] for x,y in zip(intervals,intervals[1:]))
    from bisect import bisect_left
    starts=[a for a,b in intervals];max_count=0;allpairs=0
    for a,b in intervals:
        # Count prospective larger neighbors in the reflected family.
        lo=1-b-h;hi=1-a+h
        start=max(0,bisect_left(starts,lo)-1)
        threshold=max(b-a,h/8)
        m=0
        for j in range(start,len(intervals)):
            l,u=intervals[j]
            if l>hi:break
            if u>=lo and u-l>=threshold:m+=1
        assert m<=19
        max_count=max(max_count,m);allpairs+=m
    return dict(depth=depth,alphabet=alphabet,h=str(h),count=allpairs,max=max_count)
if __name__=='__main__':
    assert __debug__
    start=time.monotonic();full='--full' in sys.argv
    out=dict(digits=0,markers=0,candidate_tests=0,overlaps=[],short=0,stopped=0,robust_B=0)
    for M in [8,12,17,31,64,101]:
        for X in [2,3,7,31,313,997,2**20,2**50]:
            for dx in [-1,1]:
                h=F(4,X*X)
                A,B=(M-h,M) if dx<0 else (M,M+h)
                for _ in range(40 if full else 2):
                    a,b,c=parse(A,B,M,X,9)
                    out['digits']+=a;out['markers']+=b;out['candidate_tests']+=c
            print('markers',M,X,out['markers'],round(time.monotonic()-start,1),flush=True)
    for A,X in [(7,4),(8,3),(9,2),(10,8)]:
        B=A+F(4,X*X)
        for k in range(1,7 if full else 5):
            for w in product(range(1,A),repeat=k):
                boundary(A,B,X,w,out)
        print('boundary',A,out['short'],out['stopped'],round(time.monotonic()-start,1),flush=True)
    for k in range(1,7 if full else 4):
        for h in [F(1,100),F(1,10000),F(1,10000000)]:
            out['overlaps'].append(short_overlap(k,6,h))
    print('done',round(time.monotonic()-start,1))
    Path('cusp-stress'+('' if full else '-small')+'.json').write_text(json.dumps(out,indent=2))
