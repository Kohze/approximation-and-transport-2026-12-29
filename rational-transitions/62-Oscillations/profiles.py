"""Arithmetic evaluations of rational transition profiles."""
from math import gcd
from fractions import Fraction as F
import json
from pathlib import Path
import mpmath as mp
mp.mp.dps = 35
root = Path(__file__).parent

def factors(h):
    p = 2
    while h > 1:
        j = 0
        while h%p == 0:
            h //= p
            j += 1
        if j: yield p,j
        p += 1

def jump(h):
    # Local factor for sum a(p^j)/p^j, tail j >= k.
    def local(p,k):
        x = F(1,p)
        return (2*x**(2*k)/((1-x)*(1-x*x))
                -(1+x)*x**(3*k)/((1-x)*(1-x**3)))
    value = 4*mp.zeta(3)/mp.zeta(4)
    for p,k in factors(h):
        r = local(p,k)/local(p,0)
        value *= mp.mpf(r.numerator)/r.denominator
    return value

def deficiency(c,x,y):
    # P(xU+yV>c), U and V uniform on [-1,1], c positive
    if c >= x+y: return 0
    if c <= abs(x-y): return F(1,2)-c/(2*max(x,y))
    return (x+y-c)**2/(8*x*y)

def profile(t,c):
    if c<0: return -profile(t,-c)
    if not c: return mp.mpf(0)
    h = t.denominator
    loss = F(0)
    q = 1
    while c*q*q < 1+h*h:
        for a in range(q):
            if gcd(a,q) != 1: continue
            r = (t-F(a,q)).denominator
            x,y = F(1,q*q),F(1,r*r)
            loss += 4*x*y*deficiency(c,x,y)
        q += 1
    return jump(h)/2-mp.mpf(loss.numerator)/loss.denominator

def residue(h,b):
    # Check the two formulas for the cusp coefficient.
    m = h*h
    w,z,count = 0,0,0
    for q in range(m):
        for a in range(m):
            if gcd(q,a,h)>1: continue
            w += min(m,gcd(m,h*q,b*q-h*a)**2)
            z += min(m,gcd(q,m)**2)
            count += 1
    assert w==z
    return str(F(w,m*count))

def checks():
    cusp = []
    for h in range(1,17):
        bset = {residue(h,b) for b in range(h) if gcd(b,h)==1}
        assert len(bset)==1
        cusp.append(dict(denominator=h,K=bset.pop(),jump=str(jump(h))))
    assert abs(profile(F(0),F(1,2))-jump(1)/2+F(9,8))<1.e-30
    assert abs(profile(F(1,2),F(1,4))-jump(2)/2+F(3,4))<1.e-30
    data = {}
    for kind in (0,1):
        obj = json.loads((root/f"sample{kind}.json").read_text())
        assert abs(obj["H"]-.125)<1.e-12
        for row in obj["records"]:
            key = row["N"],row["t0"],row["c"]
            data[key,kind] = row
    coarse = []
    for key,kind in data:
        if kind==0 and (key,1) in data:
            coarse.append(abs(data[key,0]["saw"]-data[key,1]["saw"]))
    assert len(coarse)==6 and max(coarse)<1.e-5
    output = []
    for t,c in [(F(0),F(1,2)),(F(1,2),F(1,4)),(F(0),F(0))]:
        target = float(-profile(t,c))
        rows = [data[(N,t,c),1] for N in (64,128,256,512,1024)]
        err = [abs(row["saw"]-target) for row in rows]
        assert all(v>w for v,w in zip(err,err[1:]))
        assert max(err[-1],abs(rows[-1]["recovered"]-target))<.02
        assert abs(rows[-1]["missing_pairs"]-target)>.03
        output.append(dict(t=str(t),c=str(c),target=target,errors=err))
        print(t,c,target,err)
    print("Maximum saw difference",max(coarse))
    (root/"profiles.json").write_text(json.dumps(dict(cusps=cusp,
              profiles=output,max_difference=max(coarse)),indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    checks()
