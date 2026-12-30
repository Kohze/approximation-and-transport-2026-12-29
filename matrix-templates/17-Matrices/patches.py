"""Cross-check local repair on exact paths with integer prefix restrictions.

No floating-point decisions. The generator chooses a 0/1 word satisfying
the old strict prefix conditions, then pools inversions inside equal runs.
The validator works on the common refinement of the two graph partitions.
"""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import random

from bridge import repair, verify_path, score, prefixes

def groups(x):
    return [0]+[j for j in range(1,len(x)) if x[j-1]<x[j]]+[len(x)]

def runs(v):
    c=groups(v)
    return list(zip(c,c[1:]))

def pool(v):
    # Greatest convex minorant of the cumulative sum in one equal run.
    blocks=[]
    for a in v:
        blocks.append([1,a])
        while len(blocks)>1:
            k,p=blocks[-2]
            l,q=blocks[-1]
            if p*l<=q*k: break
            blocks[-2:]=[[k+l,p+q]]
    return tuple(s for k,p in blocks for s in [F(p,k)]*k)

def slope(a,b,h):
    return tuple((v-u)/h for u,v in zip(a,b))

def generate(d,m,nsteps,rng):
    # Include large persistent cuts and several interacting scales.
    x=tuple(sorted(F(rng.choice([0,0,1,1,2,6,9,65,66,300])) for _ in range(d)))
    if rng.random()<0.45: x=(F(0),)*d
    allw=[tuple(int(i in c) for i in range(d)) for c in combinations(range(d),m)]
    raw=[(w,prefixes(w)) for w in allw]
    prev=[F(0)]*d
    path=[(F(0),x)]
    for _ in range(nsteps):
        c=groups(x)[1:-1]
        cand=[w for w,acc in raw if all(acc[j]>=prev[j] for j in c)]
        w=rng.choice(cand)
        rates=tuple(v for l,r in runs(x) for v in pool(w[l:r]))
        prev=prefixes(rates)
        t=F(rng.choice([1,1,1,2,3,7,9,16,75,250]),rng.choice([1,1,3]))
        for j in range(1,d):
            if rates[j-1]>rates[j]:
                t=min(t,(x[j]-x[j-1])/(rates[j-1]-rates[j]))
        assert t>0
        x=tuple(a+t*v for a,v in zip(x,rates))
        path.append((path[-1][0]+t,x))
    return path

def nested(d,m,nsteps,rng):
    # Long independent simultaneous triangular excursions in several
    # separated pairs of coordinates. All pairs share the same mean speed.
    assert d==2*m
    path=[]
    center=[F(100*j) for j in range(m)]
    phase=[F(0)]*m
    state=[F(1)]*m
    amps=[F(rng.choice([1,2,3,8,11,30]),rng.choice([1,1,5,10])) for _ in range(m)]
    now=F(0)
    for _ in range(nsteps+1):
        a=tuple(C+now/2+sign*D/2 for C,D in zip(center,phase) for sign in (-1,1))
        path.append((now,a))
        step=min(A-D if v>0 else D for v,A,D in zip(state,amps,phase))
        assert step>0
        now+=step
        for j in range(m):
            phase[j]+=state[j]*step
            if phase[j]==amps[j] or phase[j]==0:
                state[j]*=-1
    return path

def at(path,t):
    l=0
    h=len(path)-1
    while l+1<h:
        i=(l+h)//2
        if path[i][0]<=t: l=i
        else: h=i
    a,x=path[l]
    b,y=path[h]
    assert a<=t<=b
    if t==a: return x
    if t==b: return y
    u=(t-a)/(b-a)
    return tuple(v+(w-v)*u for v,w in zip(x,y))

def gaps(x):
    return tuple(b-a for a,b in zip(x,x[1:]))

def split_on(path,levels):
    # Cut the graph wherever a gap passes a specified threshold.
    out=[path[0]]
    for (a,x),(b,y) in zip(path,path[1:]):
        cuts=set()
        for u,v in zip(gaps(x),gaps(y)):
            for h in levels:
                if min(u,v)<h<max(u,v):
                    cuts.add((h-u)/(v-u))
        for t in sorted(cuts):
            out.append((a+(b-a)*t,tuple(u+(v-u)*t for u,v in zip(x,y))))
        out.append((b,y))
    return out

def band_time(path,r):
    total=F()
    for (a,x),(b,y) in zip(path,path[1:]):
        for u,v in zip(gaps(x),gaps(y)):
            lo,hi=sorted((u,v))
            if lo==hi:
                total+=(b-a)*int(r<lo<2*r)
            else:
                total+=(b-a)*max(0,min(2*r,hi)-max(r,lo))/(hi-lo)
    return total

def phases(path,r):
    q=split_on(path,[r,2*r])
    d=len(path[0][1])
    keep=[b>r for b in gaps(q[0][1])]
    out=[]
    changes=0
    for (a,x),(b,y) in zip(q,q[1:]):
        new=[v>r if was else v>=2*r for was,v in zip(keep,gaps(x))]
        changes+=sum(v!=w for v,w in zip(keep,new))
        keep=new
        cuts=[0]+[i+1 for i,v in enumerate(keep) if v]+[d]
        assert all(min(u,v)>=r if held else max(u,v)<=2*r
                   for held,u,v in zip(keep,gaps(x),gaps(y)))
        f=prefixes(slope(x,y,b-a))
        laws=tuple(f[i] for i in cuts)
        assert all(w.denominator==1 for w in laws)
        if out and (cuts,laws)==out[-1][2:]:
            out[-1]=(out[-1][0],b,cuts,laws)
        else:
            out.append((a,b,cuts,laws))
    return out,changes

def local(path,a,b,cuts,laws,c):
    x=at(path,a)
    y=at(path,b)
    pieces=[]
    bad=F(0)
    for i,(l,r) in enumerate(zip(cuts,cuts[1:])):
        p=int(laws[i+1]-laws[i])
        E=repair(x[l:r],y[l:r],p,b-a)
        if E is None:
            # Keep only this block unchanged, on its true breakpoints.
            E=[(F(0),x[l:r])]+[(t-a,v[l:r]) for t,v in path if a<t<b]+[(b-a,y[l:r])]
            bad=b-a
            c["short_mixed_blocks"]+=1
        elif 0<p<r-l:
            c["joined_mixed_blocks"]+=1
            if 1<p<r-l-1: c["genuine_higher_rank_blocks"]+=1
            bad=min(b-a,bad+2*(r-l)*max(x[r-1]-x[l],y[r-1]-y[l]))
        pieces.append(E)
    times=sorted(set(t for E in pieces for t,_ in E))
    Q=[(a+t,tuple(z for E in pieces for z in at(E,t))) for t in times]
    assert Q[0][1]==x and Q[-1][1]==y
    return Q,bad

def coarsened(x,y,tau,s):
    # Derive the number of plus-minus pairs by prefix summation, without
    # constructing the plus/minus word from the implementation in bridge.py.
    u=prefixes(slope(x,y,tau))
    d=len(x)
    cuts=[0]+[j for j in range(1,d)
              if x[j]+y[j]-x[j-1]-y[j-1]>2*s]+[d]
    cost=0
    for l,r in zip(cuts,cuts[1:]):
        p=u[r]-u[l]
        assert p.denominator==1 and 0<=p<=r-l
        cost+=u[r]*(r-l-p)
    return cost

def verify(path,m,s,N,c):
    d=len(path[0][1])
    T=path[-1][0]
    c["paths"]+=1
    old=verify_path(path,m,joins=False)
    vals=[(band_time(path,s*2**i),s*2**i) for i in range(N)]
    B,r=min(vals)
    assert sum(u for u,_ in vals)<=(d-1)*T
    assert N*B<=(d-1)*T
    partitions,changes=phases(path,r)
    assert changes*r<=(d-1)*r+B
    assert len(partitions)<=((d-1)*m+1)*(changes+1)
    c["phases"]+=len(partitions)
    result=[path[0]]
    risk=F()
    for a,b,cuts,laws in partitions:
        localpath,bad=local(path,a,b,cuts,laws,c)
        result+=localpath[1:]
        risk+=bad
        assert bad<=4*d*d*r
    new=verify_path(result,m,joins=False)
    for (a,x),(b,y),sign in [(path[0],path[1],1),(path[-2],path[-1],-1)]:
        A=prefixes(slope(x,y,b-a))
        t=0 if sign==1 else -2
        B0=prefixes(slope(result[t][1],result[t+1][1],result[t+1][0]-result[t][0]))
        assert all(sign*(B0[i]-A[i])>=0
                   for i in groups(path[0 if sign==1 else -1][1])[1:-1])
    ts=sorted(set(t for t,x in split_on(path,[s]))|set(t for t,x in result))
    err=F(0)
    integral=F(0)
    new_sum=F(0)
    for a,b in zip(ts,ts[1:]):
        x=at(path,a)
        y=at(path,b)
        X=at(result,a)
        Y=at(result,b)
        assert max(abs(u-v) for u,v in zip(x,X))<=2*d*r
        before=coarsened(x,y,b-a,s)
        after=coarsened(X,Y,b-a,F(0))
        integral+=before*(b-a)
        new_sum+=after*(b-a)
        if before>after:
            err+=b-a
        c["refinement_pieces"]+=1
    assert old<=integral
    assert new==new_sum
    assert err<=risk
    assert integral-new<=m*(d-m)*risk
    if new>old: c["improved_paths"]+=1
    if new<old: c["sacrificed_paths"]+=1
    if err: c["nonzero_band_costs"]+=1

def main():
    cli=ArgumentParser()
    cli.add_argument("--rounds",type=int,default=5)
    cli.add_argument("--size",type=int,default=6)
    cli.add_argument("--steps",type=int,default=32)
    cli.add_argument("--seed",type=int,default=172912)
    args=cli.parse_args()
    assert __debug__ and args.rounds>0
    rng=random.Random(args.seed)
    c=Counter()
    for d in range(2,args.size+1):
        for m in range(1,d):
            for i in range(args.rounds):
                try:
                    path=generate(d,m,args.steps,rng)
                    s=rng.choice([F(1,8),F(1,2),F(1),F(3),F(7),F(20)])
                    N=rng.randrange(1,6)
                    verify(path,m,s,N,c)
                    if 2*m==d:
                        path=nested(d,m,args.steps,rng)
                        verify(path,m,F(3),3,c)
                except Exception:
                    print("Failure at",d,m,i,s,N,flush=True)
                    raise
            print(d,m,dict(c),flush=True)
    print("Rational path checks passed.",args)

if __name__=="__main__":
    main()
