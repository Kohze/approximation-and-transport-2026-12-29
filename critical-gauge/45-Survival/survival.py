"""Finite checks for the survival recurrence, its localization and volumes."""
from fractions import Fraction as F
from random import Random
from math import gcd
from itertools import product
from pathlib import Path
import json

rng=Random(4500)
out={}
checks=0
for _ in range(500):
    size=128
    levels=7
    survivor=[True]*size
    prev=[0]*size
    before=survivor[:]
    norm=F(1)
    laws=[[F(1)]*size]
    errors=[]
    factors=[norm]
    for j in range(1,levels+1):
        events=[0]*size
        for t in range(rng.randrange(1,7)):
            start=rng.randrange(size)
            for x in range(start,start+rng.randrange(1,9)):
                events[x%size]+=1
        p=F(sum(events),size)
        span=size>>j
        next_surv=[ok and e==0 for ok,e in zip(survivor,events)]
        old=norm
        norm/=1-p
        laws.append([norm if ok else F(0) for ok in next_surv])
        factors.append(norm)
        total=F()
        for i in range(0,size,span):
            seg=range(i,i+span)
            a=sum(survivor[x] for x in seg)
            b=sum(next_surv[x] for x in seg)
            u=sum(before[x] for x in seg)
            diff=abs(sum(events[x]*before[x] for x in seg)-p*u)
            loss=sum(events[x]*(prev[x]+events[x]-1) for x in seg)
            assert abs(b*norm-a*old)<=norm*(diff+loss+p*(u-a))
            total+=abs(b*norm-a*old)
            checks+=1
        errors.append(total)
        before,survivor,prev=survivor,next_surv,events
    # Test the disjoint-cell estimate on a random dyadic partition,
    # including cells first entering the controlling grid at different levels.
    leaves=[]
    def visit(i,j):
        span=size>>j
        if j==levels or (j>0 and rng.random()<0.3):
            leaves.append((j,sum(laws[-1][i:i+span]),factors[j-1]*span))
        else:
            visit(i,j+1)
            visit(i+span//2,j+1)
    visit(0,0)
    for k in range(1,levels+1):
        excess=sum(max(F(),val-start) for j,val,start in leaves if j>=k)
        assert excess<=sum(errors[k-1:])
out.update(cell_steps=checks,disjoint_tests=500*levels)
count=0
for n in (1,2,3):
    running=F()
    for q in range(1,42):
        j=sum(gcd(q,*p)==1 for p in product(range(q),repeat=n))
        running+=F(j,q**n)
        def mobius(z):
            ps=[p for p in range(2,z+1) if z%p==0 and all(p%d for d in range(2,p))]
            return 0 if any(z%(p*p)==0 for p in ps) else (-1)**len(ps)
        assert running==sum(F(mobius(d)*(q//d),d**n) for d in range(1,q+1))
        count+=1
out['volume_identities']=count
report=json.dumps(out,sort_keys=True,indent=2)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
