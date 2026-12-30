"""Height constraint inequalities, with no floating point arithmetic.
Coordinates of the input are integers, including for comparison rows
which can leave either end of the height interval. The levelled row
uses a common denominator lcm(1,...,d).
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement
from math import lcm
import random

def water(x,c,D):
    # Find the common clipping level by sweeping the interval endpoints.
    S=sum(x)
    z=sorted([u-c for u in x]+[u+c for u in x])
    V=sum(u-c for u in x)
    a=z[0];b=0
    if c==0:return tuple(D*t for t in x)
    for t in sorted(set(z)):
        if V+b*(t-a)>=S:
            assert b and (D*(S-V))%b==0
            L=D*a+D*(S-V)//b
            w=tuple(max(D*(v-c),min(L,D*(v+c))) for v in x)
            assert sum(w)==S*D
            assert 0<=min(w) and max(w)<=max(x)*D
            return w
        V+=b*(t-a)
        b+=sum(int(t==y-c)-int(t==y+c) for y in x)
        a=t
    raise AssertionError

def spread(x):
    return sum((2*i+1-len(x))*a for i,a in enumerate(x))

def slopes(x):
    # Coefficients a of supporting lines k*r-a to the dispersion
    # of the capped row with sum r. Only active slopes are retained.
    d=len(x)
    h=j=0
    out=[]
    for k in range(d):
        if k==0 or x[k]>x[k-1]:
            out.append((k,k*h-j))
        h+=x[k]
        j+=(2*k+1-d)*x[k]
    return out

def supports(u):
    v=[max(0,a) for a in u]
    D=sum(v)-sum(u)
    d=len(u)
    h=j=0
    out=[]
    for k,x in enumerate(v):
        out.append(k*(h-D)-j)
        h+=x
        j+=(2*k+1-d)*x
    return out

def lowspread(v,q,D):
    # Independent computation of the minimum spread with v as caps.
    # Return it in units of 1/D. Sorting is already given.
    n=len(v)
    assert 0<=q<=sum(v)
    used=0
    for i,x in enumerate(v):
        if q-used<=(n-i)*x:
            z=(q-used)*D//(n-i)
            assert z*(n-i)==(q-used)*D
            return spread([a*D for a in v[:i]]+[z]*(n-i))
        used+=x
    raise AssertionError

def check(x,h,c,D,w,lines,sp,u,cnt,full):
    v=[min(h,max(0,t)) for t in u]
    actual=spread(v)*D
    assert actual>=sp,(x,h,c,w,u,"complete")
    support=supports(u)
    for k,b in lines:
        assert support[k]*D<=b,(x,h,c,w,u,k,support[k],b)
    cnt["rows"]+=1
    cnt["exterior"]+=int(u[0]<0 or u[-1]>h)
    cnt["both"]+=int(u[0]<0 and u[-1]>h)
    cnt["equal_positive"]+=int(sp==actual and sp>0)
    if full:
        # Compare the two water fillings even away from the observations.
        # The worst allowed mass on replacing negatives by zero is S+delta.
        p=[D*max(0,a) for a in u]
        inc=sum(p)-sum(w)
        events={0,sum(w)}
        events.update(sum(min(t,a) for t in w) for a in w)
        events.update(sum(min(t,a) for t in p)-inc for a in p)
        for q in events:
            if not 0<=q<=sum(w):continue
            val=lowspread(list(w),q,D)
            assert val==D*max(k*q-b for k,b in lines)
            assert lowspread(p,q+inc,D)>=val,(x,u,w,c,q)
            cnt["early"]+=1

def enumerate_rows(x,c):
    # All ordered comparison rows in the box with the same sum.
    n=len(x)
    suffix=[0]*(n+1)
    for i in reversed(range(n)):
        suffix[i]=suffix[i+1]+x[i]+c
    row=[0]*n
    def visit(i,S,last):
        a=max(last,x[i]-c,S-suffix[i+1])
        b=min(x[i]+c,S//(n-i))
        if i+1==n:
            if a<=S<=b:
                row[i]=S
                yield row
            return
        for t in range(a,b+1):
            row[i]=t
            yield from visit(i+1,S-t,t)
    yield from visit(0,sum(x),-c)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=5)
    cli.add_argument("--height",type=int,default=3)
    cli.add_argument("--random",type=int,default=50)
    cli.add_argument("--seed",type=int,default=230312)
    opt=cli.parse_args()
    assert __debug__
    cnt=Counter()
    for d in range(2,opt.max_d+1):
        D=lcm(*range(1,d+1))
        for h in range(1,opt.height+1):
            for x in combinations_with_replacement(range(h+1),d):
                for c in range(h+1):
                    w=water(x,c,D)
                    lines=slopes(w);sp=spread(w)
                    cnt["nominal"]+=1
                    for u in enumerate_rows(x,c):
                        check(x,h,c,D,w,lines,sp,u,cnt,cnt["rows"]%373==0)
            print(d,h,dict(cnt),flush=True)
    rng=random.Random(opt.seed)
    for i in range(opt.random):
        d=rng.randrange(2,31);h=rng.randrange(2,111)
        D=lcm(*range(1,d+1))
        x=sorted(rng.choices(range(h+1),k=d))
        c=rng.randrange(1,h)
        shifts=[rng.randrange(c+1) for _ in range(d//2)]
        if rng.randrange(2):shifts=[c]*(d//2)
        shifts=shifts+[-z for z in shifts]+[0]*(d%2)
        rng.shuffle(shifts)
        u=sorted(a+b for a,b in zip(x,shifts))
        w=water(x,c,D)
        check(x,h,c,D,w,slopes(w),spread(w),u,cnt,True)
        if i%10000==9999:print("random",i+1,dict(cnt),flush=True)
    print("All checks passed.",dict(cnt),opt)
