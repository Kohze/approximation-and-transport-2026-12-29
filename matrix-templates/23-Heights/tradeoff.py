"""Exact two-excess trade-off and independent optimization."""
from argparse import ArgumentParser
from fractions import Fraction as F
from collections import Counter
import random
from regret import simplex,answer,f

def mass(d,s,k,r):
    l=d//2
    xs=[*range(l+1),d]
    y=[max(F(0),f(i)-r,k*(i-k)-s) for i in xs]
    slopes=[(b-a)/(j-i) for a,b,i,j in zip(y,y[1:],xs,xs[1:])]
    p=[(b-a)/i for i,(a,b) in enumerate(zip(slopes,slopes[1:]),1)]
    assert slopes[0]==0 and all(z>=0 for z in p)
    return sum(p),p

def minimum(d,s,k):
    l=d//2
    tt=sorted({F(0),*(f(i)-max(F(0),k*(i-k)-s) for i in [*range(l+1),d])})
    a=0
    b=len(tt)-1
    if mass(d,s,k,tt[a])[0]<=1:return tt[a]
    while a+1<b:
        z=(a+b)//2
        if mass(d,s,k,tt[z])[0]>1:a=z
        else:b=z
    x,y=tt[a],tt[b]
    h=mass(d,s,k,x)[0];g=mass(d,s,k,y)[0]
    assert h>1>=g
    r=x+(y-x)*(h-1)/(h-g)
    m,P=mass(d,s,k,r)
    assert m==1
    for i in range(d+1):
        v=sum(z*j*max(0,i-j) for j,z in enumerate(P,1))
        assert v>=max(f(i)-r,k*(i-k)-s)
    return r

def independent(d,s,k):
    l=d//2
    A=[];B=[]
    for i in range(d+1):
        a=[F(-j*max(0,i-j)) for j in range(1,l+1)]
        A.append(a+[F(-1)])
        A.append(a+[F(0)])
        B.extend([-f(i),s-k*(i-k)])
    A.extend([[F(1)]*l+[F(0)],[F(-1)]*l+[F(0)]])
    B.extend([1,-1])
    v,dual=simplex(A,B,[F(0)]*l+[F(-1)])
    return v[-1]

def fast_bound(d,s):
    l=d//2
    best=F(0);index=0
    for k in range(1,l+1):
        z=k+s/k
        if z>=l:continue
        i=int(z)
        p=k*((i+1-z)/i+(z-i)/(i+1))
        assert s/(k*(z+1))<=1-p<=s/(k*z)
        r=f(d)*p-k*(d-z)
        if r>best:best=r;index=k
    return best,index

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=10)
    cli.add_argument("--trials",type=int,default=2)
    cli.add_argument("--lp",type=int,default=8)
    cli.add_argument("--seed",type=int,default=231206)
    cli.add_argument("--large",nargs="*",type=int,default=[])
    args=cli.parse_args()
    assert __debug__
    rng=random.Random(args.seed)
    cnt=Counter()
    for d in range(2,args.max_d+1):
        r0=answer(d)[0]
        last=F(f(d))
        tests=[0,r0,f(d),*(F(rng.randrange(1+100*f(d)),100) for _ in range(args.trials))]
        for s in sorted(map(F,tests)):
            r=F(0)
            for k in range(1,d//2+1):
                rk=minimum(d,s,k)
                if d<=args.lp:
                    assert rk==independent(d,s,k)
                    cnt["LP"]+=1
                cnt["lines"]+=1
                r=max(r,rk)
            assert r0<=r<=last
            if s==0:assert r==f(d)-(d-1)
            if s>=r0:assert r==r0
            fast,index=fast_bound(d,s)
            assert max(r,F(f(d//2)))==max(fast,F(f(d//2)))
            last=r
            cnt["tests"]+=1
        print(d,dict(cnt))
    for d in args.large:
        s=F(1)
        r,k=fast_bound(d,s)
        assert r>f(d//2)
        print(d,"coefficient",round(float((1-r/f(d))/(float(s/f(d))**(1/3))),8),
              "critical k",k)
    print("All checks passed.",dict(cnt),args)
