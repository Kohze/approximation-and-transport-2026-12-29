"""Exact obstacle tests for Fixed-Constants.tex.
Positive obstacles live on an integer grid. On the intervening open
segments the obstacle is zero. A dynamic program optimizes over integer
gap rows with the strict-prefix rule, independently of the union formula.
"""
from argparse import ArgumentParser
from collections import Counter
import itertools,random

def tent(h):
    return [min(i,2*h-i) for i in range(2*h+1)]

def union(b,low):
    n=len(b)-1
    assert b[0]==b[-1]==0
    delta=[0]*(n+1)
    for i,r in enumerate(low):
        assert 0<=r<=b[i]
        delta[i-r]+=1
        delta[i+r]-=1
    # Number of open intervals covering midpoints of the unit segments.
    total=0
    cover=[]
    count=0
    for inc in delta[:-1]:
        count+=inc
        assert count>=0
        cover.append(count>0)
        total+=count==0
    assert count+delta[-1]==0
    # A vertex where two open intervals abut may be an unforced tie.
    # Split into components using the strict vertex coverage test.
    margin=list(low)
    for i in range(1,n+1):margin[i]=max(margin[i],margin[i-1]-1)
    for i in range(n-1,-1,-1):margin[i]=max(margin[i],margin[i+1]-1)
    row=[0]*(n+1)
    i=0
    while i<n:
        if not cover[i]:
            i+=1
            continue
        j=i+1
        while j<n and margin[j]>0:j+=1
        for t in range(i,j+1):
            row[t]=min(t-i,j-t)
        i=j
    assert all(x<=y<=z for x,y,z in zip(low,row,b))
    assert all((u+v>0)==hit for u,v,hit in zip(row,row[1:],cover))
    assert all((v>0)==(a>0) for v,a in zip(row,margin))
    for a,z,c in zip(row,row[1:],row[2:]):
        if z>0:assert z-a>=c-z
    return total,row

def search(b,low):
    # A half-height apex can occur between integer times. The independent
    # grid has two half-steps per unit for this reason. Bounds use units
    # of 1/2. Score counts half-steps at zero.
    options={(0,0):0}
    states=0
    for j in range(1,2*len(b)-1):
        i,r=divmod(j,2)
        B=b[i]+b[i+r]
        L=0 if r else 2*low[i]
        nextset={}
        for (z,v),q in options.items():
            for w in ((0,1) if z==0 else ((-1,1) if v==1 else (-1,))):
                nz=z+w
                if L<=nz<=B:
                    k=(nz,w)
                    val=q+int(z==nz==0)
                    if nextset.get(k,-1)<val:nextset[k]=val
        assert nextset
        states+=len(nextset)
        options=nextset
    return max(options.values()),states

def check(b,low,c):
    ans,row=union(b,low)
    best,N=search(b,low)
    assert best==2*ans,(b,low,ans,best)
    c["instances"]+=1
    c["states"]+=N
    if all(v==0 for v in low):c["empty"]+=1
    if all(v==0 or u!=0 for u,v in zip(row,b)):c["full"]+=1
    if any(u>v for u,v in zip(row,low)):c["propagating"]+=1

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--height",type=int,default=3)
    cli.add_argument("--random",type=int,default=100)
    cli.add_argument("--seed",type=int,default=200301)
    opt=cli.parse_args()
    assert __debug__
    c=Counter()
    for h in range(1,opt.height+1):
        b=tent(h)
        for low in itertools.product(*(range(v+1) for v in b)):
            check(b,low,c)
        print(h,dict(c),flush=True)
    rng=random.Random(opt.seed)
    for i in range(opt.random):
        b=[0]
        for j in range(rng.randrange(1,6)):
            b.extend(tent(rng.randrange(1,32))[1:])
            b.extend([0]*rng.randrange(4))
        prob=rng.random()
        low=[rng.randrange(v+1) if rng.random()<prob else 0 for v in b]
        check(b,low,c)
        if i%10000==9999:print(i+1,dict(c),flush=True)
    print("All checks passed.",dict(c),opt)
