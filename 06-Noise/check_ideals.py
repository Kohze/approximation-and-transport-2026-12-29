"""Exact golden-ratio ideal multiplicity and derivative-coefficient checks."""
import math,argparse
from collections import Counter

def positive(a,b):
    # sign(a+b*sqrt(5)), no floating-point comparison
    if b==0:return a>0
    if a==0:return b>0
    if a>0:return b>0 or a*a>5*b*b
    return b>0 and 5*b*b>a*a

def representatives(M):
    # Exactly one generator in [sqrt(norm),rho*sqrt(norm)).
    # |alpha'|<=sqrt(M); |alpha|<rho sqrt(M).
    # Thus |k|<2 sqrt(M), |j|<3 sqrt(M) by subtraction and conjugation.
    a=math.isqrt(M)+1
    counts=Counter()
    for k in range(-2*a,2*a+1):
        for j in range(-3*a,3*a+1):
            m=abs(j*j+j*k-k*k)
            if not (1<=m<=M and positive(2*j+k,k)):continue
            # 2 alpha^2 = (2j^2+2jk+3k^2)+(2jk+k^2)sqrt(5).
            u=2*j*j+2*j*k+3*k*k
            v=2*j*k+k*k
            if positive(2*m-u,-v) or not positive(3*m-u,m-v):continue
            counts[m]+=1
    return counts

def coefficients(M):
    # Coefficients of zeta(s) L(s,chi_5) by divisor convolution.
    c=[0]*(M+1)
    for d in range(1,M+1):
        s=(0,1,-1,-1,1)[d%5]
        for j in range(d,M+1,d):c[j]+=s
    return c

def check_spline():
    import sympy as sp
    x,t=sp.symbols('x t')
    b=lambda u:u*(1-u)
    B=30*sp.integrate(b(x)*b(x+t),(x,0,1-t))
    assert sp.simplify(B-(1-t)**3*(1+3*t+t*t))==0
    assert sp.diff(B,t,2).subs(t,0)==-10
    assert sp.integrate(b(x)**2,(x,0,1))==sp.Rational(1,30)
    assert 2*sp.diff(B**2,t,6).subs(t,1)==36000
    print("Autocorrelation",sp.factor(B),"variance 10, jump coefficient 36000")

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--limit",type=int,default=20000)
    M=cli.parse_args().limit
    check_spline()
    c=representatives(M)
    d=coefficients(M)
    assert all(c[j]==d[j] for j in range(1,M+1))
    print("Norms 1 through",M,"matched.",sum(c.values()),"representatives and",len(c),"nonempty norms.")
    print("First 20 coefficients",d[1:21])
