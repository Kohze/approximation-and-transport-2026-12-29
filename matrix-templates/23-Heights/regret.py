"""Best uniform excess in the fixed relative scale problem.
Uses the slope formula, then checks the result against an independent
rational simplex for the smaller dimensions and a continuous bracket
for all dimensions. The bracket encloses exp(1) by Taylor bounds.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"18-Windows"))
from windows import simplex

def f(i):return i*i//4

def response(d,r):
    h=d//2
    xs=[*range(h+1),d]
    y=[max(F(0),f(i)-r) for i in xs]
    slopes=[(b-a)/(j-i) for a,b,i,j in zip(y,y[1:],xs,xs[1:])]
    p=[(b-a)/i for i,(a,b) in enumerate(zip(slopes,slopes[1:]),1)]
    assert slopes[0]==0 and all(z>=0 for z in p)
    return sum(p),p

def answer(d):
    h=d//2
    if h==1:return F(0),[F(1)]
    l=1
    u=h
    while u>l+1:
        m=(l+u)//2
        if response(d,F(f(m)))[0]>1:l=m
        else:u=m
    a,b=F(f(l)),F(f(u))
    x=response(d,a)[0];y=response(d,b)[0]
    assert x>1>=y
    r=a+(x-1)*(b-a)/(x-y)
    z,p=response(d,r)
    assert z==1
    # Evaluate responses at all integer abscissae, including all kinks.
    total=F(0);s=F(0);worst=F(0)
    for t in range(1,d+1):
        total+=s
        if t<=h:s+=t*p[t-1]
        loss=f(t)-total
        assert loss>=0
        if t<=h or t==d:assert total==max(F(0),f(t)-r)
        worst=max(worst,loss)
    assert worst==r
    return r,p

def check_lp(d,r):
    k=list(range(1,1+d//2))
    A=[];b=[]
    for t in range(d+1):
        vals=[j*max(0,t-j) for j in k]
        A.append([F(-z) for z in vals]+[F(-1)])
        b.append(-max(vals))
    A.extend([[F(1)]*len(k)+[F(0)],[F(-1)]*len(k)+[F(0)]])
    b.extend([1,-1])
    v,dual=simplex(A,b,[F(0)]*len(k)+[F(-1)])
    assert v[-1]==r

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=80)
    cli.add_argument("--lp",type=int,default=16)
    cli.add_argument("--extra",nargs="*",type=int,default=[])
    args=cli.parse_args()
    assert __debug__
    low=sum(F(1,factorial(i)) for i in range(36))
    high=low+F(2,factorial(36))
    lps=0;n=0
    for d in [*range(2,args.max_d+1),*args.extra]:
        r,p=answer(d)
        n+=1
        assert (r==0)==(d<=3)
        assert F(d*d,16*low)-F(1,4)<=r<=F(d*d,16*high)+F(1,4)
        if d<=args.lp:
            check_lp(d,r);lps+=1
        if d<=12:print(d,r,[str(w) for w in p])
        elif d%50==0 or d>=args.max_d:
            print(d,"normalized",round(float(r/f(d)),11),"error",float(r-d*d/(16*low)))
    print("All checks passed.",n,"dimensions,",lps,"simplex comparisons.",args)
