"""Finite diagnostics for the Fourier mass law and the sparse digit test.
Python 3.11, mpmath 1.3, NumPy 1.26.  No certified interval bounds.
"""
import argparse
import json
import math
from pathlib import Path
from mpmath import mp
import numpy as np


def transform(v):
    # Radix-two Fourier transform at the working mpmath precision.
    n = len(v)
    assert n >= 2 and n & (n-1) == 0
    roots = [mp.expjpi(-mp.mpf(2)*j/n) for j in range(n//2)]
    def step(x):
        if len(x)==1:
            return x
        u,w = step(x[::2]),step(x[1::2])
        y = [z * roots[i*(n//len(x))] for i,z in enumerate(w)]
        return [a+b for a,b in zip(u,y)] + [a-b for a,b in zip(u,y)]
    return step(v)


def spectral(power):
    # Direct samples of the *undifferentiated* profile. The spectral
    # estimate uses no knot information. Independently sum squared jumps.
    mp.dps = 52
    rho = (1 + mp.sqrt(5)) / 2
    P, c = 2 * mp.log(rho), mp.mpf(1) / 5
    scale = 2 * mp.pi * mp.sqrt(mp.mpf(2) / 9) / mp.sqrt(1 + rho**2)
    labels, jumps = [], []
    for i in range(-14, 15):
        for j in range(-14, 15):
            x = scale * (i + rho*j)
            y = scale * (rho*i - j)
            if x <= 0 or x*c >= rho:
                continue
            if abs(y) <= 13:
                labels.append((x, y*y))
            if 1 <= c*x and abs(y) <= 26:
                u = (x*c*y)**2
                m = mp.exp(-u)
                if i % 2 == j % 2 == 0:
                    m -= 4 * mp.exp(-u/4)
                jumps.append(36000 * c*c / 64 * m)
    # The norm of an omitted integer label exceeds 14, while the
    # rectangles just used fit inside a disk of radius 10 in label space.
    A = mp.fsum(m*m for m in jumps) / P
    N = 2**power
    values = []
    def B2(z):
        return (1-z)**6 * (1+3*z+z*z)**2 if z < 1 else 0
    for j in range(N):
        v = rho ** (mp.mpf(j)/N)
        total = mp.mpf(0)
        for x, y2 in labels:
            w = x/v
            total += 2*(B2(c*w)-B2(2*c*w))*mp.exp(-y2*v*v)/(w*w)
        values.append(total)
    coeff = transform(values)
    masses = [2*abs(a/N)**2 for a in coeff[:N//2]]
    rows = []
    for k in (32, 128, 512, 2048, 4096):
        if k > N//8:
            continue
        R = 2*mp.pi*k/P
        weighted = mp.fsum((2*mp.pi*i/P)**14 * masses[i] for i in range(1, k+1))
        tail = mp.fsum(masses[k+1:])
        rows.append(dict(k=k, weighted_ratio=float(weighted*mp.pi/(A*R)),
                         tail_ratio=float(tail*13*mp.pi*R**13/A)))
    print('Ratios',rows,flush=True)
    assert abs(rows[-1]['weighted_ratio'] - 1) < .12
    assert abs(rows[-1]['tail_ratio'] - 1) < .12
    return dict(samples=N, decimal_places=mp.dps, period=float(P),
                labels=len(labels), knots=len(jumps), energy=float(A), tests=rows)


def digit_test():
    # Place a two at every square. The final 100 digits act as padding.
    M = 6400
    golden = (1+math.sqrt(5))/2
    P = 2*math.log(golden)
    b = 2*math.pi*math.sqrt(2/9)
    c = 0.2
    a = [0]+[1+int(math.isqrt(j)**2 == j) for j in range(1, M+102)]
    theta = [golden] * len(a)
    for j in range(len(a)-2, -1, -1):
        theta[j] = a[j+1]+1/theta[j+1]
    xi = 1/theta[0]
    C = math.hypot(1,xi)
    i,k = np.mgrid[-15:16,-15:16].reshape(2,-1)
    keep = (i>0) | ((i==0) & (k>0))
    i,k = i[keep],k[keep]
    def B2(z):
        return np.maximum(1-z,0)**6*(1+3*z+z*z)**2
    def window(v):
        # Polynomial when both pieces are active, to avoid cancellation.
        z = c*v
        poly = np.polynomial.polynomial.polyval(z, window.coeffs)
        return np.where(z<=0.5,c*c*poly,(B2(z)-B2(2*z))/np.maximum(v*v,1e-100))
    coef = np.convolve([1,0,-5,5,0,-1],[1,0,-5,5,0,-1])
    window.coeffs = coef[2:] * (1-2**np.arange(2,11))
    assert window.coeffs[0]==30
    nodes,weights = np.polynomial.legendre.leggauss(12)
    total = length = peak = 0.
    r,iq = 0.,1.
    rows = []
    for j in range(1,M+1):
        r = 1/(a[j]+r)
        iq *= r
        if j<12:
            continue
        t = theta[j]
        y = b*(k-t*i)/(C*(t+r))
        x = b*C*(i*r+k) + (-1)**(j-1)*xi*iq**2*y
        L = 2*math.log(a[j+1]+r)
        mask = (np.abs(y)<=10) & (np.abs(x)<=math.exp((L+P)/2)/c)
        v = np.exp((nodes[:,None]+1)*L/4)
        def signal(u):
            return np.log(np.sum(2*window(np.abs(x[mask])/u)*
                                 np.exp(-(y[mask]*u)**2),axis=1))
        diff = np.abs(signal(golden*v)-signal(v))
        total += L*np.dot(weights,diff)/2
        length += L
        peak = max(peak,float(max(diff)))
        if j in (100,400,1600,6400):
            rows.append(dict(last_digit=j,mean=float(total/length),peak=peak))
    assert rows[-1]['mean'] < rows[0]['mean']/4
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--power',type=int,default=15,choices=[12,13,14,15,16])
    parser.add_argument('--out',type=Path)
    args = parser.parse_args()
    sparse = digit_test()
    print('Sparse digits',sparse,flush=True)
    data = dict(sparse=sparse,spectrum=spectral(args.power))
    out = json.dumps(data,indent=2)+'\n'
    print(out)
    if args.out:
        args.out.write_text(out,encoding='utf-8')
