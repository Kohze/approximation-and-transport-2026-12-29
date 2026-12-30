"""Arithmetic checks for the second term. No external packages."""
from math import gcd, pi, log, log1p, fsum
from pathlib import Path
from random import Random
import json

out={}
N=500000
phi=list(range(N+1))
for p in range(2,N+1):
    if phi[p]==p:
        for i in range(p,N+1,p):
            phi[i]-=phi[i]//p

checks=0
for k in range(1,151):
    for base in range(-60,61):
        for sign in (-1,1):
            # For a fixed shear image, the lift has |k| candidate numerators.
            assert sum(gcd(sign*k,a)==1 for a in range(base,base+k))==phi[k]
            checks+=1
out['shear_multiplicities']=checks

zeta=pi*pi/6
# Independent derivative via the positive series with integral tail.
der=-fsum(log(k)/(k*k) for k in range(1,N+1))-(log(N)+1)/N
euler=0.57721566490153286
C=1-euler+der/zeta
out['constant_numeric']=C
rows=[]
for Y in (100,1000,10000,100000,N):
    val=fsum((1-k/Y)*phi[k]/(k*k) for k in range(1,Y+1))
    err=log(Y)-zeta*val-C
    assert abs(err)<20*log(Y)/Y
    rows.append([Y,err])
out['summation_residuals']=rows
rng=Random(48)
checks=0
for _ in range(30000):
    H=10**(-rng.uniform(2,7))
    w=rng.uniform(1,40)
    lam=2*H/zeta
    past=lam*w
    if past>=0.25 or w<2+log(1/H):
        continue
    conditional=lam*(w-log(1/H)+0.5-C)
    estimate=-log1p(-lam*(1-conditional)/(1-past))
    approx=lam+lam**2*(log(1/H)+C)
    assert abs(estimate-approx) < 20*H**3*(1+w)**2+1e-20
    checks+=1
out['logarithmic_expansions_numeric']=checks
report=json.dumps(out,indent=2,sort_keys=True)+'\n'
Path(__file__).with_suffix('.json').write_text(report,encoding='utf8')
print(report,end='')
