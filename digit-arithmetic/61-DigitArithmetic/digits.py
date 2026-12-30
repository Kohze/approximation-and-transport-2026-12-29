"""Bounds for Hausdorff dimension with digits 1,...,N.
Requires python-flint. No asymptotic formula enters the search.
"""
from flint import arb, arb_mat, ctx
import sys
import json
from pathlib import Path
from math import comb
from time import perf_counter

def setup(K):
    # y=1-2x, f(x)=sum c_k y^k, 0<=k<K
    # F_j(x)=(1-2/(n+x))^j.
    return arb_mat(K,K,[(-2)**i*comb(j,i) if i<=j else 0
                        for i in range(K) for j in range(K)])

def calc(s,N,C,cert=False):
    K=C.nrows()
    assert s>arb(3)/4 and s<=1
    v=2*s
    Z=[(v+h).zeta(arb(3)/2)-(v+h).zeta(N+arb(3)/2) for h in range(2*K-1)]
    H=arb_mat(K,K)
    for j in range(K):
        w=arb(1)
        for i in range(K):
            H[i,j]=Z[i+j]*w
            w=w*(v+i+j)/(2*(i+1))
    # Solve with normalization c_0=1 and a free constant residual.
    B=H*C
    for i in range(K):
        B[i,i]-=1
    rhs=arb_mat(K,1,[B[i,0] for i in range(K)])
    for i in range(K):
        B[i,0]=int(i==0)
        for j in range(1,K):
            B[i,j]=-B[i,j]
    sol=B.solve(rhs)
    value=sol[0,0]
    assert value.is_finite()
    if not cert:
        return value.mid()
    c=[arb(1)]+[sol[i,0].mid() for i in range(1,K)]
    positive=1-sum(t.abs_upper() for t in c[1:])
    assert positive>0
    # Recalculate residual for an actual polynomial with exact dyadic coefficients.
    residual=(H*C)*arb_mat(K,1,c)
    main=residual[0,0]-1
    error=sum((residual[i,0]-c[i]).abs_upper() for i in range(1,K))
    # On |y|=2, |n+x|>=n-1/2, |1-2/(n+x)|<=3, and
    # sum(n-1/2)^(-2s) < 8 by the integral test.
    norm=sum(a.abs_upper()*3**i for i,a in enumerate(c))
    error+=8*norm*arb(2)**(1-K)
    if main>error:
        return 1,main-error
    if main< -error:
        return -1,-main-error
    return 0,main

def enclose(N,K,places):
    ctx.prec=5*K+160
    C=setup(K)
    a=arb('0.94').mid()
    b=arb(1)
    u=calc(a,N,C)
    v=calc(b,N,C)
    for it in range(15):
        if abs(v)<arb(10)**(-places-1):
            break
        a,b=b,(b-v*(b-a)/(v-u)).mid()
        u,v=v,calc(b,N,C)
    scale=10**places
    r=int((b*scale).floor().unique_fmpz())
    lo,hi=r-2,r+3
    sign1,margin1=calc(arb(lo)/scale,N,C,True)
    sign2,margin2=calc(arb(hi)/scale,N,C,True)
    if (sign1,sign2)!=(1,-1):
        raise ArithmeticError((N,it,r,sign1,sign2,margin1,margin2))
    return dict(N=N,lo=str(lo),hi=str(hi),places=places,degree=K-1,
                min_margin=float(min(margin1.lower(),margin2.lower())))

if __name__=="__main__":
    K,places=map(int,sys.argv[1:3])
    rows=[]
    for arg in sys.argv[3:]:
        t0=perf_counter()
        row=enclose(int(arg),K,places)
        rows.append(row)
        print(row,round(perf_counter()-t0,2),flush=True)
        Path(__file__).with_name('cert'+str(K)+'.json').write_text(
            json.dumps(rows,indent=2)+'\n',encoding='utf-8')
