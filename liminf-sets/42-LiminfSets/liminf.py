"""Arithmetic checks for draft 42. Run with assertions enabled."""
from itertools import product
from math import gcd, prod
import json
from pathlib import Path
from random import Random

def factors(x):
    return [p for p in range(2,x+1) if x%p==0 and
            all(p%j for j in range(2,p))]

def jordan(m,n):
    d=factors(m)
    return (m//prod(d))**n * prod(p**n-1 for p in d)

out={}
checks=zero=0
for m,q,h in product(range(1,56),range(1,63),range(24)):
    d=gcd(m,q)
    hist={}
    for j in range(m):
        for z in range(-((h-j*q)//m), (h+j*q)//m+1):
            t=q*j-m*z
            assert -h<=t<=h
            hist[t]=hist.get(t,0)+1
    assert hist=={t*d:d for t in range(-(h//d),h//d+1)}
    for n in (1,2,3,7):
        total=sum(hist.values())**n-hist[0]**n
        assert total<=(3*h)**n
        checks+=1
        zero+=int(total>0 and n>1)
out.update(determinant_counts=checks,with_zero_coordinates_allowed=zero)
rng=Random(420)
checks=0
for n in range(1,5):
    for m in range(2,25):
        points=[j for j in product(range(m),repeat=n) if gcd(*j,m)==1]
        assert len(points)==jordan(m,n)
        for t in range(6):
            w=rng.randrange(1,m+1)
            lo=[rng.randrange(m-w+1) for _ in range(n)]
            count=sum(all(a<=x<a+w for a,x in zip(lo,j)) for j in points)
            div=sum(m%d==0 for d in range(1,m+1))
            assert abs(count*m**n-w**n*len(points))<=m**n*n*div*(w+1)**(n-1)
            checks+=1
out['local_primitive_counts']=checks
checks=0
for n,h in product((1,2,3,4),range(1,41)):
    for den in range(1,65):
        for num in range(1,den+1):
            # child selector gamma=num/den, radius ratio rho/(Q^-tau)=h/17
            a,b=(1,1) if h*den>=17*num else (h*den,17*num)
            assert ((17+h)*a*num)**n <= (2*h*b*den)**n
            checks+=1
out['two_scale_comparisons']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
