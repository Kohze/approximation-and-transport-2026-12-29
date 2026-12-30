"""Evaluate the first-digit integral by direct integration on rectangles.

Integrate t first. In the half y>z with first digit of y equal
to j and that of z strictly larger, a=1/(j+1)<y<1/j=b, 0<z<a.
The remaining kernel is log((1+y)/(1+z))/(y-z)^2. Write
r=(1+z)/(1+y). The z integral is the increment of
F(r)=-r log(r)/(1-r) - log(1-r), divided by 1+y. As y varies,
the antiderivative of F(r)/r in r is Li2(r)-Li2(1-r). Its
drop from 1 to 1-x is 2 Li2(x)+log(x) log(1-x).
Both orientations count, hence a factor of two.
This route checks the limiting integral in the manuscript.
"""
from math import fsum,log,log1p,pi
from pathlib import Path
import argparse, json


def drop(x):
    assert 0<x<=0.5
    p=x
    terms=[]
    n=1
    while p/n**2>1.e-17*x:
        terms.append(p/n**2)
        p*=x
        n+=1
    return 2*fsum(terms)+log(x)*log1p(-x)


def pair(j):
    k=j+1
    return 2*fsum([drop(1/(k*k)),drop(1/(k+1)),-drop(1/k)])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    records=[]
    values=[]
    for j in range(1,2**18+1):
        v=pair(j)
        assert v>0
        values.append(v)
        if j & (j-1)==0:
            s=fsum(values)
            error=pi**2/3-s
            assert 0<error<8*(1+log(j))/j
            records.append(dict(cutoff=j,integral=s,error=error))
    print(records[-1])
    if opt.out:
        opt.out.write_text(json.dumps(records,indent=2,sort_keys=True)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
