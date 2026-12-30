"""Independent finite profile and Fourier computations for the second moment."""
from fractions import Fraction as F
import math
import json
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product
import numpy as np

def grids(Q):
    return {q:[F(a,q) for a in range(q) if math.gcd(q,a)==1]
            for q in range(1,Q+1)}

def pairs(Q):
    data = defaultdict(Counter)
    g = grids(Q)
    for q,r in product(g,repeat=2):
        for a,b in product(g[q],g[r]):
            data[(a+b)%1][min(q,r),max(q,r)] += 1
    return data

def density(x,a,b):
    # x >= 0, a >= b
    return max(0,min(2*b,a+b-x))/(4*a*b)

def cdf(x,a,b):
    if x<0: return 1-cdf(-x,a,b)
    if x<=a-b: return F(1,2)+x/(2*a)
    return 1-max(0,a+b-x)**2/(8*a*b)

def energy(weights,lam):
    breaks = set()
    parts = []
    for (q,r),count in weights.items():
        a,b = F(1,q*q),F(1,r*r)
        w = 4*a*b*count
        parts.append((a,b,w))
        for x in (-a-b,-a+b,a-b,a+b):
            breaks.update([x,x-lam])
    def f(x):
        if lam==0:
            return sum(w*density(abs(x),a,b) for a,b,w in parts)**2
        y = sum(w*(cdf(x+lam,a,b)-cdf(x,a,b)) for a,b,w in parts)
        return y*y/lam
    # Boole rule integrates the polynomial squared exactly on each piece.
    total = F(0)
    pts = sorted(breaks)
    for x,y in zip(pts,pts[1:]):
        total += (y-x)*sum(w*f(x+(y-x)*F(j,4)) for j,w in
                      enumerate([7,32,12,32,7]))/90
    return total

def ramanujan(q):
    # Fourier coefficients computed from primitive grid points, rounded
    # to integers after verifying real and imaginary residuals.
    v = np.fft.fft([int(math.gcd(q,a)==1) for a in range(q)])
    assert np.max(abs(v-v.real.round())) < 1.e-10
    return v.real.round()

def fourier(Q,u,modes,steps):
    table = {q:ramanujan(q) for q in range(1,Q+1)}
    totals = np.zeros(len(steps))
    for pos in range(1,modes+1,65536):
        n = np.arange(pos,min(pos+65536,modes+1))
        v = sum(table[q][n%q]*np.sinc(2*u*n/q**2)/q**2 for q in table)
        for i,k in enumerate(steps):
            h = u*float(k)
            totals[i] += 32*(h or u)*np.sum((v**4)*np.sinc(n*h)**2)
    return totals

def lcm_check(K):
    # Exact rational grid counts and the lcm identity at finite truncation.
    a = grids(K)
    for d,e in product(a,repeat=2):
        counts = Counter((x+y)%1 for x,y in product(a[d],a[e]))
        # Full grids via divisor sums.
        full = Counter((F(i,d)+F(j,e))%1 for i in range(d) for j in range(e))
        assert len(full)==math.lcm(d,e)
        assert set(full.values())=={math.gcd(d,e)}
        assert all(full[x]>=counts[x] for x in counts)
    sig = [F(0)]+[sum(F(1,j) for j in range(1,i+1) if i%j==0)
                  for i in range(1,K+1)]
    def inv(p):
        z=[F(0)]
        for n in range(1,K+1):
            z.append(sig[n]**p-sum(z[j] for j in range(1,n) if n%j==0))
        return z
    for p,r in [(1,1),(2,2),(2,3)]:
        a,b,c = inv(p),inv(r),inv(p+r)
        for m in range(1,K+1):
            assert c[m]==sum(a[d]*b[e] for d in range(1,m+1)
                    for e in range(1,m+1) if math.lcm(d,e)==m)
    return K

def run():
    K = lcm_check(32)
    Q = 5
    data = pairs(Q)
    unique = {}
    for x,v in data.items():
        if x.denominator in unique:
            assert v == unique[x.denominator][0]
        else:
            unique[x.denominator]=[v,0]
        unique[x.denominator][1]+=1
    u = 1/4096
    steps = [F(0),F(1,2),F(1),F(3)]
    y = sorted(data)
    dist = min((b-a)%1 for a,b in zip(y,y[1:]+y[:1]))
    assert (4+max(steps))*u < dist
    B = sum(4*F(len(v),q*q)*F(len(w),r*r)
            for q,v in grids(Q).items() for r,w in grids(Q).items())
    modes = 2**21
    numeric = fourier(Q,u,modes,steps)
    estimates = []
    for k,n in zip(steps,numeric):
        main = sum(m*energy(row,k) for row,m in unique.values())
        unmerged = sum(m*count*energy({qr:1},k)
                 for row,m in unique.values() for qr,count in row.items())
        correction = float(B**2)*u*float(k or 1)
        expected = float(main)-correction
        assert type(main) is F and abs(n-expected)<1.e-6
        assert float(main-unmerged)>.1
        print(k,float(main),float(unmerged),expected,n,n-expected)
        estimates.append(dict(ratio=str(k),energy=str(main),unmerged=str(unmerged),
                 predicted=expected,fourier=n,error=n-expected))
    out = dict(Q=Q,centres=len(data),min_distance=str(dist),slope=str(B),
               u=u,modes=modes,grid_bound=K,checks=estimates)
    Path(__file__).with_name("energy.json").write_text(
              json.dumps(out,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    run()
