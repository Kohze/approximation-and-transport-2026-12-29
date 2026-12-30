"""Exact finite checks of the local replacement in draft 17.

The constructor follows collisions of moving groups, independent of the
pointwise clipping equation. The verifier checks that equation on every
linear piece plus the prefix rules at all cuts, including the two ends.
Only the standard library is needed.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement
from argparse import ArgumentParser
import random

def advance(a,p):
    """Raise the bottom p positions until the whole row ties."""
    k=len(a)
    out=[(F(0),a)]
    if not 0<p<k:
        return out
    while a[0]!=a[-1]:
        pivot=a[p-1]
        l=a.index(pivot)
        r=k-a[::-1].index(pivot)
        v=F(p-l,r-l)
        times=[]
        if r<k:
            times.append((a[r]-pivot)/v)
        if l>0 and v!=1:
            times.append((pivot-a[l-1])/(1-v))
        t=min(times)
        assert t>0
        a=tuple(z+t*(1 if i<l else v if i<r else 0) for i,z in enumerate(a))
        out.append((out[-1][0]+t,a))
        assert len(out)<=k
    return out

def mirror(a):
    return tuple(-z for z in reversed(a))

def repair(a,b,p,T):
    k=len(a)
    assert len(b)==k and sum(b)-sum(a)==p*T and T>=0
    assert all(0<=v-u<=T for u,v in zip(a,b))
    if not 0<p<k:
        return [(F(0),a),(T,b)]
    up=advance(a,p)
    down=advance(mirror(b),p)
    rev=[(T-t,mirror(v)) for t,v in reversed(down)]
    if up[-1][0]>rev[0][0]:
        return None
    if up[-1][0]==rev[0][0]:
        assert up[-1]==rev[0]
        rev=rev[1:]
    return up+rev

def prefixes(row):
    x=F(0)
    ans=[x]
    for e in row:
        x+=e
        ans.append(x)
    return ans

def check_fill(a,p,t,x):
    """Check all coordinates simultaneously admit one clipping height."""
    assert sum(x)-sum(a)==p*t
    assert all(b<=y<=b+t for b,y in zip(a,x))
    assert all(x[j-1]<=x[j] for j in range(1,len(a)))
    high=min((y for b,y in zip(a,x) if y<b+t),default=max(x))
    low=max((y for b,y in zip(a,x) if b<y),default=min(x))
    assert low<=high
    assert tuple(min(b+t,max(b,low)) for b in a)==x
    for j in range(1,len(a)):
        if x[j-1]<x[j]:
            assert sum(x[:j])-sum(a[:j])==min(j,p)*t

def check_advance(a,p,c):
    path=advance(a,p)
    k=len(a)
    assert path[-1][0]<=k*(a[-1]-a[0])
    for (t,x),(s,y) in zip(path,path[1:]):
        check_fill(a,p,t,x)
        check_fill(a,p,(s+t)/2,tuple((u+v)/2 for u,v in zip(x,y)))
        check_fill(a,p,s,y)
        c["forward_pieces"]+=1
    c["rows"]+=1

def score(a,b,T,p,initial=None,final=None):
    """Returns integral, start and end slopes when input is a single piece."""
    assert T>0
    k=len(a)
    v=tuple((y-x)/T for x,y in zip(a,b))
    assert all(0<=u<=1 for u in v)
    assert all(a[i]<=a[i+1] and b[i]<=b[i+1] for i in range(k-1))
    u=prefixes(v)
    assert u[-1]==p
    cuts=[0]+[j for j in range(1,k) if a[j]>a[j-1] or b[j]>b[j-1]]+[k]
    assert all(u[j].denominator==1 for j in cuts)
    for x,prev,sign in [(a,initial,1),(b,final,-1)]:
        if prev is None: continue
        assert all(sign*(u[j]-prev[j])>=0 for j in range(1,k) if x[j]>x[j-1])
    indices=[i for l,r in zip(cuts,cuts[1:]) for i in range(l,l+int(u[r]-u[l]))]
    assert len(indices)==p
    rate=sum(k-i-1 for i in indices)-p*(p-1)//2
    assert 0<=rate<=p*(k-p)
    return T*rate, u

def verify_path(path,p,joins=True):
    k=len(path[0][1])
    prev=[min(j,p) for j in range(k+1)] if joins else None
    final=[max(0,p+j-k) for j in range(k+1)] if joins else None
    total=F(0)
    for i,((l,a),(r,b)) in enumerate(zip(path,path[1:])):
        part,prev=score(a,b,r-l,p,prev,final if i+2==len(path) else None)
        total+=part
    return total

def sample_test(a,p,rng,c):
    k=len(a)
    R=max(1,a[-1]-a[0])
    T=F(4*k*R+rng.randrange(1,11))
    # A translated second row guarantees feasibility, with an independent
    # shape chosen from another simple path after a tied middle segment.
    tail=tuple(sorted(F(rng.randrange(0,int(2*R)+1),2) for _ in a))
    dx=(sum(a)+T*p-sum(tail))/k
    b=tuple(z+dx for z in tail)
    path=repair(a,b,p,T)
    assert path is not None
    gain=verify_path(path,p)
    assert T*p*(k-p)>=gain>=(T-2*k*R)*p*(k-p)
    c["independent_exits"]+=1
    c["joined_pieces"]+=len(path)-1

def main():
    cli=ArgumentParser()
    cli.add_argument("--side",type=int,default=10)
    cli.add_argument("--exits",type=int,default=20)
    cli.add_argument("--seed",type=int,default=121416)
    args=cli.parse_args()
    assert __debug__ and args.side>=2
    rng=random.Random(args.seed)
    c=Counter()
    for k in range(2,args.side+1):
        for v in combinations_with_replacement(range(args.side-k+1),k-1):
            a=tuple(map(F,(0,)+v))
            for p in range(1,k):
                check_advance(a,p,c)
                if rng.randrange(args.exits)==0:
                    sample_test(a,p,rng,c)
        print(k,dict(c),flush=True)
    print("Exhaustive forward checks and sampled joins passed.",args)

if __name__=="__main__":
    main()
