"""Exact finite test for the rational-phase construction in draft 65.

Checks robustness in addition to the moving test, for arbitrary exterior
tails on the marked prefix. The following tail itself still must
belong to R in the theorem. No truncation of real continued fractions.
Run: python robust_cases.py --full
"""
import sys,time,json
from math import gcd
from random import Random
from fractions import Fraction as F
from collections import Counter
from pathlib import Path


def step(M,j):
    a,b,c,d=M
    return b,a+j*b,d,c+j*d
I=(1,0,0,1)
def matrix(w):
    M=I
    for j in w:M=step(M,j)
    return M
def bounds(M):
    a,b,c,d=M
    e=F(b,d);f=F(a+b,c+d)
    return min(e,f),max(e,f)
def digits(p,q):
    # 0 < p/q < 1
    w=[]
    while p:
        j,s=divmod(q,p)
        w.append(j)
        p,q=s,p
    return tuple(w)
def congruence(M,a,b):
    _,p,_,q=M
    r=gcd(a*q-b*p,b*q)
    assert b*b%r==0
    return r
def threshold(M,T,a,b):
    r=congruence(M,a,b)
    return min(T,T*b*b/(r*r))
def safe_prefix(w,T):
    # Supremum of L+Delta on all exterior tails at every digit.
    # L+Delta is increasing as a function of the tail after the digit.
    # Use integer cross multiplication throughout.
    a,b,c,d=I
    tail=[(0,1)]*len(w)
    p,q,r,s=I
    for i in reversed(range(len(w))):
        h,k=(q,s) if q*(r+s)>=(p+q)*s else (p+q,r+s)
        tail[i]=(h,k)
        j=w[i]
        p,q,r,s=r,s,p+j*r,q+j*s
    for i,j in enumerate(w):
        h,k=tail[i]
        u=(j*d+c)*k+h*d;v=k*d
        # L=u/v; Delta=(-1)^i/(d^2 L)
        assert T.denominator*(u*u*d*d+(-1)**i*v*v)<=T.numerator*u*v*d*d,(i,w,T)
        a,b,c,d=step((a,b,c,d),j)
def robust(w,A):
    # The upper endpoint of each arm even with arbitrary exterior values.
    p,q,r,s=I
    tails=[None]*len(w)
    for i in reversed(range(len(w))):
        tails[i]=max(F(q,s),F(p+q,r+s))
        p,q,r,s=r,s,p+w[i]*r,q+w[i]*s
    a,b,c,d=I
    for i,j in enumerate(w):
        if j+2>A:
            left=max(F(c,d),F(a+c,b+d))
            assert j+left+tails[i]<=A,(w,i,A,j,left,tails[i])
        a,b,c,d=step((a,b,c,d),j)

def codes(c):
    w=digits(c.numerator,c.denominator)
    assert w[-1]>=2
    return (w,w[:-1]+(w[-1]-1,1))
def example(rng,T,a,b,length,mode,res,counts):
    # A safe initial word fixing an open interval away from the pole.
    pre=(1,2)*5
    while True:
        M=matrix(pre)
        lo,hi=bounds(M)
        if M[3]>256*b*b and not lo<=F(a,b)<=hi:break
        pre+=(1,2)
    U=I;word=[]
    for i in range(length):
        R=threshold(M,T,a,b)
        c,d=U[2:];hold=F(c,d)
        top=max(hold,F(U[0]+c,U[1]+d))
        # The reversal matrix is U-transpose.
        cap=int(R-top-1)
        assert cap>=1
        j=rng.choice([1,1,1,2,2,3,cap,cap]) if mode==0 else rng.randint(1,cap) if mode==1 else cap if i%2==0 else 1
        assert j+top+1<=R
        M=step(M,j);U=step(U,j);word.append(j)
    w=pre+tuple(word)
    assert M==matrix(w)
    p,q=M[1],M[3]
    side=(-1)**len(w)
    c=F(a,b)+(F(p,q)>F(a,b))
    rational=c-F(p,q);P,Q=rational.numerator,rational.denominator
    assert 0<P<Q and Q*congruence(M,a,b)==b*q
    assert q<=b*Q and Q<=b*q and q>100*b*b
    partner,= [z for z in codes(rational) if (-1)**len(z)==-side]
    jy=(6*max(Q*Q,q*q)+Q*Q-1)//(Q*Q)
    assert 6<=jy<=6*b*b+1
    safe_prefix(partner+(jy,),T)
    robust(partner+(jy,),T-F(1,100*b*b*q))
    y=bounds(matrix(partner+(jy,)))
    yd=sorted([side*(rational-z)*q*q for z in y])
    assert F(1,9*b*b)<=yd[0]<=yd[1]<=F(1,6)
    assert lo<rational+F(p,q)-y[1]<=rational+F(p,q)-y[0]<hi
    coarse=bounds(M)
    assert coarse[0]<c-y[1] and c-y[0]<coarse[1]
    for j,sign in [(2,side),(16*b*b,-side)]:
        safe_prefix(w+(j,),T)
        robust(w+(j,),T-F(1,100*b*b*q))
        x=bounds(matrix(w+(j,)))
        sums=[sign*(xx+yy-c)*q*q for xx in x for yy in y]
        assert min(sums)>0 and max(sums)<1
        res['certified_sides']+=1
        res['positions']+=len(w)+len(partner)+2
    res['max_bits']=max(res['max_bits'],q.bit_length(),Q.bit_length())
    counts[str(F(q,Q))]+=1
    res['orientation'][0 if side==1 else 1]+=1
    res['cases']+=1

if __name__=="__main__":
    assert __debug__
    start=time.monotonic();rng=Random(6566);full='--full' in sys.argv
    res=dict(cases=0,certified_sides=0,positions=0,max_bits=0,orientation=[0,0],by_denominator={})
    for b in range(2,25 if full else 7):
        counts=Counter()
        for a in range(1,b):
            if gcd(a,b)>1:continue
            for N in [32*b*b,100*b*b+7]:
                T=F(N*b+a,b)
                for _ in range(12 if full else 1):
                    for mode in range(3):
                        for n in ([2,5,11,28,61] if full else [2,11]):
                            example(rng,T,a,b,n,mode,res,counts)
        res['by_denominator'][str(b)]=dict(counts)
        print(b,res['cases'],res['positions'],round(time.monotonic()-start,1),flush=True)
        Path('robust-cases'+('' if full else '-small')+'.json').write_text(json.dumps(res,indent=2))
