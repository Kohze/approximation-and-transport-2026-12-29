"""Finite checks for the matrix gauge draft, with no external packages."""
from math import log1p,exp,isclose
from itertools import product
from pathlib import Path
from random import Random
import json

out={}
rng=Random(460)
checks=0
for _ in range(2500):
    full=(1<<72)-1
    cells=[255<<(8*i) for i in range(9)]
    events=[rng.getrandbits(72)&rng.getrandbits(72)&rng.getrandbits(72) for _ in range(14)]
    states=[full]
    for e in events:
        states.append(states[-1]&~e)
    late=rng.randrange(8,13)
    early=rng.randrange(0,late)
    prev=states[-2]
    past=states[late]
    older=states[early]
    hit=events[-1]
    near=events[late:-1]
    target=rng.randrange(20)
    for cell in cells:
        loss=(cell&prev&hit).bit_count()
        err=abs(100*(cell&past&hit).bit_count()-target*(cell&past).bit_count())
        pairs=sum((cell&older&h&hit).bit_count() for h in near)
        singles=sum((cell&older&h).bit_count() for h in near)
        assert abs(100*loss-target*(prev&cell).bit_count())<=err+100*pairs+target*singles
        checks+=1
out['delayed_cell_tests']=checks
checks=0
for x,y in product(range(-18,19),repeat=2):
    if not (x or y):
        continue
    for R,S in product(range(1,12),repeat=2):
        a,b=abs(x),abs(y)
        # 2(a*S+b*R) possible nonzero determinants times max chord parameter.
        if a*S>=b*R:
            assert 4*(a*S+b*R)*R<=8*R*S*a
        else:
            assert 4*(a*S+b*R)*S<=8*R*S*b
        checks+=1
out['determinant_chords']=checks

checks=0
for m,n,j in product(range(1,7),range(1,7),(2,5,20,50,100,1000)):
    # Simpson integration on a unit log block. Product of shell area, width and Jacobian.
    N=512
    def integrand(z):
        u=exp(z)
        cross=2**m*u**(-n)/(j+z)
        return cross*n*2**(n-1)*u**(n-1)*u
    value=sum((1 if k in (0,N) else 4 if k%2 else 2)*integrand(k/N)
              for k in range(N+1))/(3*N)
    exact=n*2**(m+n-1)*log1p(1/j)
    assert isclose(value,exact,rel_tol=1e-12)
    checks+=1
out['numerical_volume_tests']=checks
report=json.dumps(out,sort_keys=True,indent=2)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
