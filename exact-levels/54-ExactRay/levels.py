"""Exact finite checks for the prescribed-level construction. Requires SymPy."""
from random import Random
from pathlib import Path
from math import isqrt
import json
from sympy import eye,zeros,diag,Rational as R,Matrix

rng=Random(54)
out={}
checks=0
# Test scalar lattice products for two quadratic tails using integer arithmetic.
# alpha=[0;one,one,...], beta=[0;two,two,...], one,two in 1..4.
scale=10**14
def floor_tail(k):
    return (isqrt((k*k+4)*scale**2)-k*scale)//2

for k in range(1,5):
    for l in range(1,5):
        a,b=floor_tail(k),floor_tail(l)
        for M in [5,17,50,100]:
            for j in range(1,351):
                for i0 in [j*a//scale,-j*M-j*b//scale]:
                    for i in [i0-1,i0,i0+1]:
                        left=abs(i*scale-j*a)-j
                        right=abs((i+j*M)*scale+j*b)-j
                        assert min(left,right)>0
                        assert 12*left*right>=scale*(M*scale+a+b+2)
                        checks+=1
out['scalar_products']=checks

def small(m,n):
    return Matrix(m,n,lambda i,j:R(rng.randint(-3,3),200))
def unit(m):
    v=Matrix([rng.randint(-3,3) for i in range(m)])
    v[0]=1
    return v/max(abs(x) for x in v)
def correct(u,w):
    return eye(u.rows)+(w-u)*u.T/(u.T*u)[0]

checks=0
for m in range(1,5):
    for n in range(1,5):
        if m+n<3:
            continue
        for trial in range(25):
            p,r=small(m,n),small(n,m)
            u,s=eye(m+n),eye(m+n)
            u[:m,m:]=p
            s[m:,:m]=r*(eye(m)-p*r).inv()
            g=s*u
            assert g[m:,:m]==g[m:,m:]*r
            assert g[:m,m:]==g[:m,:m]*p
            w,z=unit(m),unit(n)
            v=w.col_join(z)
            warped=g*v
            H=diag(correct(warped[:m,:],w),correct(warped[m:,:],z))
            q=zeros(m+n,1)
            offset=0 if m>=2 else m
            q[offset],q[offset+1]=v[offset+1],-v[offset]
            T=eye(m+n)+(1/H.det()-1)*q*q.T/(q.T*q)[0]
            assert T*H*g*v==v and (T*H).det()==1
            checks+=1
out['restored_vectors']=checks

checks=0
for P in [10,100,1000,10000]:
    total=ordinary=0
    for j in range(1,1001):
        ordinary+=j*j
        total+=P*j*j+2*j+7*j+1
        assert 6*ordinary==j*(j+1)*(2*j+1)
        assert 0<total-ordinary*P<=10*j*j
        assert j*(total-ordinary*P)<=30*ordinary
        checks+=1
out['time_schedule']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')