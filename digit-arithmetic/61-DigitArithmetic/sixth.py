"""Cross-check the sixth term with raw rational words. Numerical only."""
from math import gcd
import mpmath as mp
import json
from pathlib import Path
from itertools import combinations
mp.mp.dps=50
A=1/mp.zeta(2)
B=A*mp.zeta(3)
C=A*mp.zeta(5)
def regular(M):
    # Constant terms after subtracting (-1)^i Z/(j+1).
    def r(i,j):
        if i>j:
            p=(-1)**(i-j)*mp.mpf(i+1)/(j+1)
            return p*r(j,i)+A*(-1)**i/(j+1)*sum(mp.mpf(2)/(k+2) for k in range(j,i))
        if i==0: return [0,0,B/3,B/2,2*B/3-C/15][j]
        if i==1: return -r(0,j)-A/(1+j)-1-j+(j==1)
        assert i==j==2
        return M
    def t(i,j):
        return (-1)**i*mp.binomial(1+i+j,i)/(1+i+j)
    def p(i,j):return mp.mpf((-1)**i)/(j+1)
    f=sum(p(i,5-i)*t(5-i,i)-r(i,4-i)*t(4-i,i) for i in range(5))+p(5,0)*t(0,5)
    for i,k in combinations(range(4),2):
        for j,l in combinations(range(4),2):
            if i+k+j+l!=4:continue
            f+=(p(i,j)*r(k,l)+r(i,j)*p(k,l)-p(i,l)*r(k,j)-r(i,l)*p(k,j))*(t(j,i)*t(l,k)-t(j,k)*t(l,i))
    return -f
assert mp.almosteq(regular(1)-regular(0),mp.mpf(1)/3)
v=5*A/9+11-mp.mpf(2)/3
out={}
for q in range(2,5001):
    num=0
    for a in range(1,q):
        if gcd(a,q)!=1: continue
        b=pow(a,-1,q)
        num+=9*a*a*(b*b+(q-b)**2)-18*a*(q-2*b)+6-2*q**4
    v+=mp.mpf(num)/(3*q**6)
    if q in (10,30,100,300,1000,2000,3000,4000,5000):
        out[q]=[str(v),str(regular(v))]
        print(q,mp.nstr(v,16),mp.nstr(regular(v),16),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
