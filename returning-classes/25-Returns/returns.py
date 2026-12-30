"""Exact tests of the score, comparison slopes, and linear equations."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement
from argparse import ArgumentParser
from random import Random

def roots(w):
    return sorted(y-x for y in w for x in w if y>x)

def score(w):
    return sum(max(0,x-y) for j,y in enumerate(w) for x in w[:j])

def compare(rs,q):
    for i,x in enumerate(rs):
        if q<=x:return i+F(q,x)
        q-=x
    raise AssertionError

def direct(w,b):
    v=list(w);v.remove(b)
    word=[b]+sorted(v,reverse=True)
    s=score(word)
    assert score([-x for x in reversed(word)])==s
    return s

def check(w,b,R=None):
    a=w[0];c=w[-1];n=len(w)
    assert a<b<=0 and b<c and sum(w)==0
    rs=roots(w)
    N=len(rs);D=sum(rs)
    missing=[x-b for x in w if x>b]
    g=min(missing)
    Q=sum(missing)
    k=len(missing)
    assert D-direct(w,b)==Q
    assert D-direct(w,a)==sum(x-a for x in w)
    assert direct(w,c)==D
    assert sum(rs[-k:])-Q>=b-a
    eps=F(b-a,c-a)
    if R is None:
        R=1+int((-n*a/eps-a)/g)
    rate=2*(1+R*(1-F(b,c)))
    y=D-Q*(R*rate)/((1+R)*(rate-1))
    u=N-k+F(-n*a,g*R+a)
    assert y>D-Q and u<N-k+eps<=compare(rs,D-Q)<compare(rs,y)
    # The limiting periodic recurrence, ignoring the negligible entry ramp.
    start=F(Q*R,rate-1)
    assert (start+R*Q)/rate==start
    assert D-(start+R*Q)/(1+R)==y
    return y,compare(rs,y),u

def tables(d,h):
    cnt=Counter()
    for n in range(3,d+1):
        for mid in combinations_with_replacement(range(h+1),n-2):
            a=(0,)+mid+(h,)
            w=[n*x-sum(a) for x in a]
            if len(set(w))<3:continue
            cnt['flows']+=1
            if len(set(w))<len(w):cnt['repeated']+=1
            for b in sorted(set(w))[1:-1]:
                cnt['directions']+=1
                if b>0:
                    cnt['dual']+=1
                    check([-i for i in reversed(w)],-b)
                else:
                    check(w,b)
                    if b==0:cnt['zero']+=1
        print(n,dict(cnt))
    return cnt

def linear(rng,trials):
    cnt=Counter()
    for _ in range(trials):
        n=rng.randint(3,26)
        k=rng.randint(1,n-1)
        low=[rng.randint(-80,80) for _ in range(n-k)]
        if not any(low):low[0]=1
        j=max(range(n-k),key=lambda j:abs(low[j]))
        p=low[j]
        e=F(1,rng.randint(1,10000000))
        for _ in range(k):
            # All other columns contribute one freely chosen intercept.
            v=F(rng.randint(-20000,20000),rng.randint(1,99))
            x=(rng.randint(-10,10)*e/10-v)/p
            assert abs(p*x+v)<=e
            y=x-(p*x+v)/p
            assert p*y+v==0 and abs(y-x)<=e/abs(p)
            cnt['repaired']+=1
    print(dict(cnt))

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=8)
    cli.add_argument("--height",type=int,default=6)
    cli.add_argument("--trials",type=int,default=500)
    cli.add_argument("--seed",type=int,default=250127)
    args=cli.parse_args()
    assert __debug__
    assert check([-1,0,1],0,13)==(F(82,27),F(68,27),F(9,4))
    c=tables(args.max_d,args.height)
    linear(Random(args.seed),args.trials)
    print("All checks passed.",dict(c),args)
