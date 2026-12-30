"""Independently maximize the dimension gap over the state list."""
from math import gcd
import argparse

def brute(m,n):
    d=m+n
    # Multiply all costs by d^2.
    best=-1
    best_state=None
    for a in range(1,d):
        r=m*a%d
        for b in range(a,d,d//gcd(m,n)):
            v=m*n*(a*(d-a)+(b-a)*(d-b))+r*(d-r)
            if v>best: best,best_state=v,(a,b)
    return best,best_state

def test(M):
    shapes=0
    for d in range(2,M+1):
        for m in range(1,d):
            n=d-m
            g=gcd(m,n)
            k=(d//g)*((g+1)//3)
            a=(d-k)//2
            c=d-k-a
            r=m*a%d
            opt=m*n*(a*k+c*k+a*c)+r*(d-r)
            best,pair=brute(m,n)
            assert opt==best,(m,n,best,pair,k,a,opt)
            remainder=4*r*(d-r)-m*n*((d-k)%2)
            assert remainder in (0,d*d,m*d,n*d)
            assert 0<=remainder<=d*d
            for i in range(1,d):
                v=[m*n*j*(d-j)+(j*m%d)*(d-j*m%d) for j in (i-1,i,i+1)]
                assert v[0]+v[2]<=2*v[1]
            shapes+=1
    print("Maximum gap and concavity confirmed for",shapes,"shapes, total size through",M)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--max-d",type=int,default=128)
    assert __debug__
    test(cli.parse_args().max_d)
