"""Arithmetic checks for extremal columns and transformed denominators.
No floating point calculations are used in this file.
"""
from collections import deque, Counter
from itertools import product
from math import gcd
from fractions import Fraction
from pathlib import Path
import argparse, json


def orbits(M):
    total=0
    record=0
    witnesses=[]
    for m in range(2,M+1):
        # Only the two positive branch matrices. No use of inverses.
        mark=bytearray(m*m)
        queue=deque([(0,1,0)])
        mark[1]=1
        visited=0
        while queue:
            p,q,distance=queue.popleft()
            assert gcd(p,q,m)==1
            visited+=1
            for b in ((p+q)%m,(p+2*q)%m):
                j=q*m+b
                if not mark[j]:
                    mark[j]=1
                    queue.append((q,b,distance+1))
        assert visited==sum(gcd(p,q,m)==1 for p in range(m) for q in range(m))
        if distance>record:
            record=distance
            witnesses.append((m,p,q,distance))
        total+=visited
    return dict(moduli=M-1,visited=total,records=witnesses)


def primitive(a,b,c,e):
    return gcd(a,b,c,e)==1 and a*e!=b*c


def matrices(K):
    count=Counter()
    for a,b,c,e in product(range(-K,K+1),repeat=4):
        if not primitive(a,b,c,e):
            continue
        count["tested"]+=1
        m=abs(a*e-b*c)
        if m==1:
            count["unimodular"]+=1
            continue
        # Combine adjugate columns to find a primitive kernel vector mod m.
        for r in range(m):
            p,q=e-r*b,-c+r*a
            if gcd(p,q,m)==1:
                break
        assert gcd(p,q,m)==1
        assert (a*p+b*q)%m==0 and (c*p+e*q)%m==0
        if r:
            count["needed_second_column"]+=1
        # Reduce the input and obtain a genuine denominator.
        p,q=p//gcd(p,q),q//gcd(p,q)
        if q==0 or c*p+e*q==0:
            # One of the three equivalent lifts works by nonsingularity.
            for u,v in ((p+m,q+m),(p,q+m),(p+m,q)):
                if v and c*u+e*v:
                    g=gcd(u,v)
                    p,q=u//g,v//g
                    break
        assert q and c*p+e*q
        assert gcd(a*p+b*q,c*p+e*q)==m
        # Test the signed error formula at x=37/101, avoiding poles.
        h=37*c+101*e
        if h:
            new=Fraction(37*a+101*b,h)-Fraction(a*p+b*q,c*p+e*q)
            left=((c*p+e*q)//m)**2*new
            right=Fraction((a*e-b*c)*(37*q-101*p)*(c*p+e*q),m*m*h)
            assert left==right
            count["reduced_error"]+=1
    return dict(count)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    M,K=(512,18) if opt.full else (48,5)
    result=dict(max_modulus=M,max_entry=K)
    result["orbits"]=orbits(M)
    result["matrices"]=matrices(K)
    raw=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if opt.out:
        opt.out.write_text(raw,encoding="utf-8")
    print(raw)


if __name__=="__main__":
    main()
