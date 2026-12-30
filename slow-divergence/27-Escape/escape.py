"""Finite exact checks for Slow-Divergence.tex.
Every matrix exponent and every time in the checks is rational.
"""
from argparse import ArgumentParser
from itertools import combinations_with_replacement
from collections import Counter
from fractions import Fraction as F
from random import Random

def score(v):
    return sum(max(0,x-y) for j,x in enumerate(v) for y in v[j+1:])

def comparison(w,cnt):
    a=w[0];c=w[-1]
    R=sorted(x-y for x in w for y in w if x>y)
    n=len(R);D=sum(R)
    X=sum(max(x,0) for x in w)
    B=sum(F(x,x-a) for x in w if x>0)
    Bdual=sum(F(-x,c-x) for x in w if x<0)
    t=D-X
    for i,r in enumerate(R):
        if t<=r:
            val=i+F(t,r);break
        t-=r
    assert n-min(B,Bdual)<=val<=n-F(X,c-a)
    same=(len({x for x in w if x>0})==1 or len({x for x in w if x<0})==1)
    if same:
        assert n-min(B,Bdual)==val==n-F(X,c-a)
        cnt["matching"]+=1
    cnt["lists"]+=1
    return R,B

def bridge(w,r,cnt):
    n=len(w);a=w[0];c=w[-1]
    u=F(-(a+c),n-2)
    assert a<u<c
    x=F(r+F(r,n-1),c-a)
    y=(u-a)*x/(c-u)
    start=[-r]+[F(r,n-1)]*(n-1)
    def step(v,s,t):
        assert sum(s)==0
        z=[p+q*t for p,q in zip(v,s)]
        assert z==sorted(z) and z[0]<0 and sum(z)==0
        return z
    mid=step(start,[c,a]+[u]*(n-2),x)
    end=step(mid,[a,c]+[u]*(n-2),y)
    assert mid[0]==mid[1]<mid[2]
    assert end[0]<end[1] and end[1]==end[-1]
    cnt["bridges"]+=1
    return -end[0],x+y

def mainphase(w,h,r,cnt):
    a=w[0];c=w[-1];b=max(x for x in w if x<=0)
    d=min(x for x in w if x>0)
    X=sum(x for x in w if x>0)
    k=len([x for x in w if x>0])
    D=score(w[::-1])
    p=-h;loss=F(0);t=F(0)
    for v,l in [(a,3*r),(b,r*r),(d,F(h-3*r*a-b*r*r-r,d))]:
        assert l>0
        rem=list(w)
        rem.remove(v)
        direct=D-score([v]+rem[::-1])
        assert direct==sum(max(x-v,0) for x in w)
        if b<=v<=d:
            assert direct==X-k*v
        p+=v*l;t+=l
        assert p<0
        loss+=direct*l
    assert p==-r
    assert loss-X*t==3*r*(sum(x-a for x in w)-X)-k*(-r+h-3*r*a)
    cnt["phases"]+=3
    return t

def boxes(w,R,B,rng,cnt):
    a=w[0];n=len(w);X=sum(x for x in w if x>0)
    L=R[-1]*R[0]*rng.randint(2,30)
    first=F(L,R[-1]);last=F(L,R[0])
    cuts=sorted({F(L,z) for z in R} | {first+F(i,6)*(last-first) for i in range(1,6)})
    base=F(0);extra=F(0)
    for s,t in zip(cuts,cuts[1:]):
        widths={}
        for z in set(R):
            # Width is the larger of enlarged child width and the
            # parent width clipped by the ordinary ball.
            widths[z]=min(z*t,max(z*s,L))
            assert z*t-widths[z]==max(0,z*t-L)-max(0,z*s-L)
        for i,k,j in [(i,k,j) for i in set(w) for k in set(w) for j in set(w) if i>k>j]:
            # Exponent of V_ik U_kj, the matrix cross term.
            assert (i-k)*t+max(L,(k-j)*s)>=widths[i-j]
            cnt["chains"]+=1
        factor=sum(R)*t-sum(widths[z] for z in R)
        saving=F(0)
        for i in w:
            if i>0 and (i-a)*s>=L:
                gain=i*t-a*s-widths[i-a]
                assert gain==i*(t-s)
                saving+=gain
        assert 0<=saving<=factor
        base+=factor;extra+=saving
        cnt["layers"]+=1
    assert base==sum(R)*last-len(R)*L
    assert extra==X*last-B*L
    cnt["balls"]+=1

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=6)
    cli.add_argument("--height",type=int,default=5)
    cli.add_argument("--trials",type=int,default=100)
    cli.add_argument("--seed",type=int,default=271112)
    args=cli.parse_args()
    assert __debug__
    rng=Random(args.seed)
    cnt=Counter()
    for n in range(3,args.max_d+1):
        for v in combinations_with_replacement(range(args.height+1),n-2):
            z=(0,)+v+(args.height,)
            if len(set(z))<3:continue
            w=[n*x-sum(z) for x in z]
            R,B=comparison(w,cnt)
            r=rng.randint(1,28)
            h,reset=bridge(w,r,cnt)
            length=mainphase(w,h,r,cnt)
            if rng.randrange(12)==0:
                boxes(w,R,B,rng,cnt)
        print(n,dict(cnt))
    for j in range(args.trials):
        w=sorted(rng.sample(range(-24,25),rng.randrange(3,10)))
        w=[x*len(w)-sum(w) for x in w]
        R,B=comparison(w,cnt)
        boxes(w,R,B,rng,cnt)
        if j%1000==999:print("random",j+1,dict(cnt))
    print("All checks passed.",dict(cnt),args)
