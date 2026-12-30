"""Finite checks for variable segment lengths and marker recovery."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
from pathlib import Path
from random import Random

rng=Random(56)
out={}
checks=0
for n in range(1,9):
    for starts,ends in product(range(2**n),repeat=2):
        i=next((i for i in range(n) if starts&(1<<i)),n)
        e=max(i,ends.bit_length())
        assert starts%(1<<i)==0 and ends>>e==0
        if e>i:
            assert starts&(1<<i) and ends&(1<<(e-1))
        assert i+(e-i)+(n-e)==n
        checks+=1
out['cutting_rules']=checks

checks=0
for T,p in product([1,4,11],[1,2,7]):
    R=2*T+2*p
    seen=set()
    for word in product([1,2,3,7],repeat=6):
        end=0
        marks=[]
        for length in word:
            end+=length+R
            marks.append(end-p)
        recovered=[]
        start=0
        for pos in marks:
            recovered.append(pos+p-R-start)
            start=pos+p
        assert tuple(recovered)==word and tuple(marks) not in seen
        seen.add(tuple(marks))
        checks+=1
out['marker_words']=checks

checks=0
for _ in range(120):
    # A finite collection of letters, with integer multiplicities.
    base=rng.randint(2,7)
    R=rng.randint(1,8)
    sizes={1,2}|{j+rng.randint(0,2) for j in range(1,rng.randint(3,10))}
    counts={j+R:rng.randint(1,5)*base**(j+R) for j in sizes}
    weight=sum(F(c,base**j) for j,c in counts.items())
    assert weight>=2
    distribution={0:1}
    for k in range(1,11):
        data=Counter()
        for u,v in distribution.items():
            for j,c in counts.items():
                data[u+j]+=v*c
        assert sum(F(v,base**u) for u,v in data.items())==weight**k
        assert max(F(v,base**u) for u,v in data.items())>=F(2**k,1+k*max(counts))
        distribution=data
        checks+=1
out['weighted_counts']=checks

report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')