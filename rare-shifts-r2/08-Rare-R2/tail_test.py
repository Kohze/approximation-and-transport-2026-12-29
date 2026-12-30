"""Rare-shift tail diagnostics. Python 3.11 and mpmath 1.3, assertions enabled."""
from fractions import Fraction as F
import argparse
import json
import math
from pathlib import Path
from mpmath import mp

def gauss_iso(u):
    # Solve log Phi(-x) = log u directly. The probabilities can be tiny.
    v = mp.log(u)
    t = mp.sqrt(-2*v)
    z = mp.findroot(lambda x: mp.log(mp.erfc(x/mp.sqrt(2))/2)-v,
                    (t-1,t), tol=mp.mpf('1e-56'))
    return mp.exp(-z*z/2)/mp.sqrt(2*mp.pi)

def strip(R,beta,x):
    # nu = 6 and lambda = 2. Integrate the exact first marginal.
    R = mp.mpf(R)
    r = mp.exp(-R**2/2)*R**(-2)
    pi = r*R**beta
    u = r*x
    v = pi+(1-pi)*u
    I = gauss_iso(pi)
    mass = (I-gauss_iso(v)+(1-pi)*gauss_iso(u))/I
    return R**(2+beta)*mass/(beta*mp.log(R))

def strip_trials():
    mp.dps=85
    rows=[]
    for R in [10,100,1000,10000,1000000]:
        x = mp.mpf(1)
        a,b = (strip(R,i,x) for i in [1,2])
        rows.append(dict(R=R,beta1=float(a),beta2=float(b),
                         beta1_residual=float(a-x-1/mp.log(R)),
                         corrected_error=float(2*b-a-x)))
        for x in map(mp.mpf,['0.01','0.25','1','3','12']):
            for i in (1,2):
                v=strip(R,i,x)
                d=x*(1-mp.log(x))/(i*mp.log(R))
                if R>=10000:
                    assert abs(v-x-d)<mp.mpf('0.01')
    assert abs(rows[-1]['corrected_error'])<1.e-6
    return rows

def exact_windows():
    # Normalized atomic measures with atoms on both sides of each seam.
    count=0
    for z in [F(1,3),F(1),F(7,4),F(3)]:
        for j in range(10):
            a=z*F(3,2)**j/2
            for point in (2*a,3*a):
                for v in [point-F(1,100),point,point+F(1,100)]:
                    integrated=sum(y*min(1,max(v/y-2,0))
                                   for y in (z*F(3,2)**i/2 for i in range(12)))
                    assert integrated==max(0,v-z)-max(0,v-z*F(3,2)**12)
                    count+=1
    return count

def model():
    # Atoms at ±2**j with mass 2**(-6*j) on each side, j>=1.
    # Mass left over is equally split at ±sqrt((1-2/15)/(1-2/63)).
    # Use lambda=0 so n/r = B**6. The input here is the *ideal*
    # integrated tail, not an estimate of the transport costs.
    log2=math.log(2)
    def value(logB,z,ramp):
        k=math.floor((logB+math.log(z))/log2)
        return sum(x**(-6)*(min(1,max(0,x-2)) if ramp else max(0,x-z))
                   for x in (math.exp(i*log2-logB) for i in range(k,k+28)))
    rows=[]
    for nbits in (16,64,256,1024,4096):
        maxerr=0.
        for k in range(32):
            n=(2**nbits)*(32+k)//32
            def size(m):
                u=math.log(m)
                return (u+math.log(4*u))/2
            for z in (.5,.75,1,1.25,1.75,2,3):
                g=value(size(n),z,False)
                total=0.
                for j in range(28):
                    a=F(z)*F(3,2)**j/2
                    m=int(n*a*a)
                    total+=float(a)**(-5)*value(size(m),2,True)
                maxerr=max(maxerr,abs(g-total))
        rows.append(dict(power=nbits,maximum_absolute_error=maxerr))
    assert rows[-1]['maximum_absolute_error']<rows[0]['maximum_absolute_error']/50
    return rows

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--out',type=Path)
    opt=cli.parse_args()
    data=dict(thin_strip=strip_trials(),atomic_tests=exact_windows(),
              discrete_model=model())
    s=json.dumps(data,indent=2)+'\n'
    print(s)
    if opt.out:
        opt.out.write_text(s,encoding='utf-8')
