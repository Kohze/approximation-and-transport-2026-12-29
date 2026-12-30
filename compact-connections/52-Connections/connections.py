"""Exact block and concatenation checks. Requires SymPy."""
from random import Random
from pathlib import Path
import json
from sympy import eye,zeros,diag,Rational as R,Matrix

rng=Random(52)
def small(r,s):
    return Matrix(r,s,lambda i,j:R(rng.randint(-3,3),200))

def upper(u):
    m,n=u.shape
    M=eye(m+n)
    M[:m,m:]=u
    return M

def lower(v):
    return upper(v.T).T

def cross(u,v):
    m,n=u.shape
    return diag((eye(m)-u*v).inv(),eye(n)-v*u)

def perturb(u,v):
    return (eye(u.rows)-u*v).inv()*u

def size(M):
    return max(abs(t) for t in M)

def zeta(m,n):
    P=eye(m)+small(m,m)
    Q=eye(n)+small(n,n)
    Q[:,0]=Q[:,0]/(P.det()*Q.det())
    return diag(P,Q)

out={}
checks=0
for m in range(1,6):
    for n in range(1,6):
        axes=[]
        for i in range(m):
            for j in range(n):
                u=zeros(m,n)
                u[i,j]=1
                for k in range(n):
                    for h in range(m):
                        v=zeros(n,m)
                        v[k,h]=1
                        axes.append(list(u*v)+list(-v*u))
        assert Matrix(axes).rank()==m*m+n*n-1
        checks+=1
out['spanning_ranks']=checks

checks=0
for m in range(1,5):
    for n in range(1,5):
        for i in range(50):
            u,v=small(m,n),small(n,m)
            C=cross(u,v)
            w=perturb(u,v)
            assert C.det()==1
            assert upper(w)*lower(v)==lower(v*(eye(m)-u*v))*C*upper(u)
            checks+=1
out['crossings']=checks

# Real group return equations represented by formal right factors.
# These check the algebra of joining. No lattice returns are assumed.
checks=0
for m,n in [(1,1),(1,2),(2,1),(2,2),(1,3),(3,1)]:
    for _ in range(5):
        data=[(small(m,n),zeta(m,n),small(n,m)) for i in range(5)]
        for base in [5,43,997]:
            D=m+n
            a=diag(base**n*eye(m),R(1,base**m)*eye(n))
            eps=R(1,base**D)
            right,Z=eye(D),eye(D)
            start,V=zeros(m,n),zeros(n,m)
            model=eye(D)
            for i,(u,z,v) in enumerate(data):
                right=right*upper(-u)*a.inv()*z*lower(v)
                w=perturb(u,V)
                start+=eps**i*(Z*upper(w)*Z.inv())[:m,m:]
                C=cross(u,V)
                tmp=C.inv()*lower(V*(eye(m)-u*V))*C
                V=v+eps*(z.inv()*tmp*z)[m:,:m]
                Z=Z*C*z
                model=model*(cross(u,data[i-1][2]) if i else eye(D))*z
                assert a**(i+1)*upper(start)*right==Z*lower(V)
                assert max(size(Z-model),size(V-v),size(start-data[0][0]))<eps
                checks+=1
out['joined_prefixes']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')