"""Verify the finite projections of the change of variables, including
the logarithmic energy coboundary. Integer and rational arithmetic.
Run with no arguments, using the Python standard library.
"""
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import itertools,math,json
from pathlib import Path
assert __debug__

@lru_cache(maxsize=None)
def powers(n):
    r=[]
    for p in range(2,n+1):
        if n==1:break
        if n%p:continue
        q=1
        while n%p==0:q*=p;n//=p
        r.append((p,q))
    return r

@lru_cache(maxsize=None)
def points(n):
    parts=powers(n)
    v=[]
    for p,q in parts:
        scale=(n//q)*pow(n//q,-1,q)
        v.append([(scale,scale*j) for j in range(q)]+
                 [(scale*j,scale) for j in range(0,q,p)])
    return [(sum(x for x,y in a)%n,sum(y for x,y in a)%n)
            for a in itertools.product(*v)]

def local(x,y,p,q):
    if x%p:return (y*pow(x,-1,q))%q
    return q+(x*pow(y,-1,q))%q

def key(x,y,n):
    return tuple(local(x,y,p,q) for p,q in powers(n))

@lru_cache(maxsize=None)
def levels(n):
    a=points(n)
    out={}
    for p,P in powers(n):
        q=p
        out[p]=[]
        while q<=P:
            rows=[local(x,y,p,q) for x,y in a]
            assert len(set(rows))==q+q//p
            out[p].append((q,rows))
            q*=p
    return out

def energies(n,wt):
    # All coefficients are rational multiples of log p. Compare separately.
    total=sum(wt)
    d={}
    for p,windows in levels(n).items():
        val=F(0);prev=total*total
        for q,groups in windows:
            masses=Counter()
            for group,w in zip(groups,wt):masses[group]+=w
            curr=(q+q//p)*sum(w*w for w in masses.values())
            val += F((curr-prev)*p*p,(p*p-1)*q*total*total)
            prev=curr
        d[p]=val
    return d

def valuation(z,p):
    k=0
    while z%p==0:k+=1;z//=p
    return k

@lru_cache(maxsize=None)
def target(n):
    a=points(n);ids={key(x,y,n):j for j,(x,y) in enumerate(a)}
    assert len(ids)==len(a)
    funcs=[[1]*len(a),[1+(i*i+17*i+9)%29 for i in range(len(a))],
           [int(i%3==0)*(1+i%7) for i in range(len(a))]]
    return ids,[(wt,energies(n,wt)) for wt in funcs]

def test(B,n):
    a,b,c,d=B
    D=abs(a*d-b*c); m=n*D
    ids,functions=target(n); A=points(m)
    pre=[];mass=[0]*len(ids)
    for i,(x,y) in enumerate(A):
        X,Y=a*x+b*y,c*x+d*y
        g=math.gcd(X,Y,D)
        j=ids[key(X//g,Y//g,n)]
        # Change the representative by an invertible multiplier and lifts.
        r=-1 if i%2 else m+1
        xx=r*x+m*(i%13-6); yy=r*y+m*(i%11-5)
        Z,W=a*xx+b*yy,c*xx+d*yy
        assert math.gcd(Z,W,D)==g
        assert ids[key(Z//g,W//g,n)]==j
        pre.append((j,g));mass[j]+=g*g
    assert all(v*len(ids)==D*len(A) for v in mass)
    count=0
    for wt,E in functions:
        vals=[wt[j]*g*g for j,g in pre]
        assert sum(vals)*len(wt)==sum(wt)*D*len(vals)
        Ep=energies(m,vals)
        by_g=Counter()
        for v,(j,g) in zip(vals,pre):by_g[g]+=v
        for p,q in powers(m):
            # Difference of the two entropies after applying the weights.
            cost=sum(v*(2*valuation(g,p)-valuation(D,p)) for g,v in by_g.items())
            assert Ep[p]-E.get(p,0)==F(cost,sum(vals)),(B,n,p)
            count+=1
    return len(A),count

def matrices():
    for a,b,c,d in itertools.product(range(-3,4),repeat=4):
        B=(a,b,c,d)
        if B<=(-a,-b,-c,-d):continue
        D=abs(a*d-b*c)
        if D and math.gcd(*B)==1:yield B
    for D in [16,24,27,32,36,49,60,72,81,120,125,144,210,225,256]:
        for e in [1,-1]:
            # (1  2; 1  3) diag(1,eD) (2 3; 1 2)
            v=e*D
            yield (2+2*v,3+4*v,2+3*v,3+6*v)

def main():
    dets=Counter()
    row=[]
    tests=class_tests=identities=0
    for a,b,c,d in matrices():
        D=a*d-b*c
        assert D and math.gcd(a,b,c,d)==1
        dets[D]+=1
        for n in [1,2,3,4,5,6,8,9,10,12,15,20,24,30,36,60]:
            cl,ids=test((a,b,c,d),n)
            tests+=1;class_tests+=cl;identities+=ids
        if sum(dets.values())%200==0:print(tests,class_tests,flush=True)
    data={'matrices':sum(dets.values()),'signed_determinants':dict(sorted(dets.items())),
          'projection_tests':tests,'source_classes':class_tests,
          'separate_energy_coefficients':identities,'target_functions_per_test':3}
    print(data)
    Path('covariance.json').write_bytes((json.dumps(data,indent=2)+'\n').encode())

if __name__=='__main__':main()
