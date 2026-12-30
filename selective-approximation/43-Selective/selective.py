"""Exact finite tests for Selective rational approximation."""
import json
from itertools import product
from math import gcd
from pathlib import Path
from random import Random

out={}
rows=[]
M=1
for p in (2,3,5,7,11,13,17):
    M*=p
    count=0
    for j in range(1,M):
        if gcd(j,M)!=1:
            continue
        q=M+pow(j,-1,M)
        z=(q*j-1)//M
        assert M<q<2*M and q*j-M*z==1 and gcd(q,z)==1
        # Both endpoints of the requested interval lie inside the exclusion.
        for sign in (-1,1):
            assert abs((j*M*M+sign)*q-z*M**3) < 3*M*M
        count+=1
    rows.append([M,count])
out['primorials_and_forced_neighbors']=rows
checks=0
for M,q in product(range(1,43),repeat=2):
    d=gcd(M,q)
    for H in range(15):
        count=0
        for j in range(M):
            count+=(q*j+H)//M+(H-q*j)//M+1
        for n in (1,2,5):
            assert count**n-d**n == ((1+2*(H//d))*d)**n-d**n
            assert count**n-d**n <= (3*H)**n
            checks+=1
out['determinant_tests']=checks
rng=Random(43)
checks=0
for _ in range(25000):
    cap=rng.randrange(2,10000000)
    weights=[rng.randrange(1,cap//2+1) for _ in range(rng.randrange(1,20))]
    s=0
    for w in weights:
        if s*2>=cap:
            break
        s+=w
    assert s<=cap
    assert s*2>=cap or s==sum(weights)
    checks+=1
out['truncation_tests']=checks
report=json.dumps(out,sort_keys=True,indent=2)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
