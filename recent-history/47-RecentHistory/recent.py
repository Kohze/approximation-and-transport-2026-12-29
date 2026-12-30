"""Exact finite checks for the local history criterion."""
from fractions import Fraction as F
from random import Random
from math import gcd
from pathlib import Path
import json

out={}
checks=0
for k in range(1,17):
    for bits in range(1<<k):
        # Bit zero denotes the most recent interval.
        total=0
        prefix=1
        for d in range(1,k+1):
            total+=prefix*int((bits>>d)==0)
            prefix*=-((bits>>(d-1))&1)
        assert total+prefix==int(bits==0)
        checks+=1
out['boolean_identities']=checks
rng=Random(47)
checks=0
for _ in range(5000):
    d=[rng.randrange(0,20) for i in range(12)]
    u=[F(x,x+500) for x in d]
    p=[F(1)]
    for h in u:
        p.append(p[-1]*(1-h))
    prod=F(1)
    for i in reversed(range(12)):
        prod/=1-u[i]
        assert prod==p[i]/p[-1]
        checks+=1
out['normalization_ratios']=checks

def measure(intervals):
    end=total=F()
    for a,b in sorted(intervals):
        total+=max(0,b-max(a,end))
        end=max(b,end)
    return total

# Small rational examples. The truncated values are recorded, not expected
# to equal the conditional values at these finite denominators.
bands=[]
for Q in (2,4,8,16,32,64):
    band=[]
    for q in range(Q,2*Q):
        radius=F(3,5*q*q)
        for a in range(1,q):
            if gcd(q,a)==1:
                band.append((F(a,q)-radius,F(a,q)+radius))
    bands.append(band)

def survival(a,b):
    return 1-measure(sum(bands[a:b],[]))

count=0
for i in range(1,len(bands)):
    for start in range(i):
        base=survival(start,i)
        assert base>0
        prev=sum(bands[start:i],[])
        ends={F(0),F(1)}
        for a,b in prev+bands[i]:
            ends.update([a,b])
        delta={}
        for j,seq in enumerate((prev,bands[i])):
            for a,b in seq:
                for x,d in ((a,1),(b,-1)):
                    delta.setdefault(x,[0,0])[j]+=d
        state=[0,0]
        direct=xprev=F()
        for x in sorted(ends):
            if state[0]==0 and state[1]>0:
                direct+=x-xprev
            state=[s+t for s,t in zip(state,delta.get(x,(0,0)))]
            xprev=x
        assert direct/base==1-survival(start,i+1)/base
        count+=1
out['conditional_interval_checks']=count
out['last_block_conditional_by_start']=[float(1-survival(i,6)/survival(i,5)) for i in range(5)]
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
