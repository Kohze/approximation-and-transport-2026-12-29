"""Exact point membership for the illustration in All-Limits.
Only the typeset coordinates and the limiting integrals use floating point.
"""
from math import gcd,sqrt
from collections import Counter
import argparse

def sign(a,b):
    # Sign of a + b*sqrt(2) for integers.
    if b<0: return -sign(-a,-b)
    if a>=0: return int(a>0 or b>0)
    return 1 if 2*b*b>a*a else -1

def count(k,save=False):
    M=2**k
    Q=M*M
    m=M+1
    assert k>=4
    points=[]
    hist=Counter()
    for q in range(-2*Q,2*Q+1):
        # x=(1+sqrt(2)/(2Q))/m. Both the perturbation of q/m
        # and the allowed error are small enough to fix the nearest j.
        j=(q+m//2)//m
        if gcd(q,j)!=1: continue
        a=2*Q*(q-m*j)
        b=q
        d=2*M*m
        if sign(a-2*d,b)>0 or sign(a+2*d,b)<0: continue
        l=m*j-q
        marked=(q%2==0 and j%2==1)
        if marked: assert l%2
        hist[(l,False)]+=1
        if marked: hist[(l,True)]+=1
        if save: points.append((q/Q,(a+b*sqrt(2))/d,marked))
    assert hist[(0,False)]==2
    assert all(abs(l)<=3 for l,_ in hist)
    return hist,points

def mass(k,marked):
    hist,_=count(k)
    return sum(v for (l,b),v in hist.items() if b==marked)/2**k

def predicted(marked):
    L=[2+sqrt(2),2.,2-sqrt(2)]
    w=[.5,0.,1/3] if marked else [1,.5,2/3]
    return 2*sum(x*y for x,y in zip(L,w))

def figure(k):
    _,pts=count(k,True)
    for marked in (False,True):
        print("Panel",int(marked))
        for x,y,tag in pts:
            if not marked or tag:
                print("(%.7f,%.7f)"%(x,y))

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--figure",type=int)
    cli.add_argument("--powers",type=int,nargs="+",default=[4,5,6,7,8,9,10,11])
    args=cli.parse_args()
    if args.figure:
        figure(args.figure)
    else:
        print("k  total/V   marked/V   errors")
        a=predicted(False)
        b=predicted(True)
        print("Predicted limits",a,b)
        for k in args.powers:
            hist,_=count(k)
            x,y=[sum(v for (l,c),v in hist.items() if c==tag)/2**k for tag in (False,True)]
            print(k,x,y,abs(x-a),abs(y-b),flush=True)
            print("  absolute line index, total, marked (both signs)")
            for i in range(4):
                print(" ",i,*[sum(v for (l,c),v in hist.items() if abs(l)==i and c==tag)
                          for tag in (False,True)])
