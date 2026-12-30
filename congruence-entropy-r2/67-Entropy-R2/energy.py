"""Arithmetic of entropy, root changes and affinities using exact fractions.

No floating-point evaluation of transcendental functions enters the tests.
Entropy and energy are represented as coefficients of log primes.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import argparse,json
from shells import valuation_factors, quotient


def coefficient(f,p):
    return sum(t*(dict(valuation_factors(t.numerator)).get(p,0)
                  -dict(valuation_factors(t.denominator)).get(p,0))
               for t in f)/len(f)


def cells(reps,d):
    q=quotient(d)
    return [q[a%d,b%d] for a,b in reps]


def energy(m,reps,f,partitions):
    n=len(reps)
    assert sum(f)==n
    result={}
    for p,k in valuation_factors(m):
        previous=F(1)
        total=F()
        squares=F()
        for i in range(1,k+1):
            masses=Counter()
            for cell,t in zip(partitions[p**i],f):
                masses[cell]+=t
            s=sum(x*x for x in masses.values())/(n*n)
            squares+=s
            norm=s*(p+1)*p**(i-1)
            assert norm>=previous
            total+=F(p**2,(p*p-1)*p**i)*(norm-previous)
            previous=norm
        # Independently sum lengths of common paths, including the
        # geometric continuation of two equal terminal cells.
        assert total==squares+s/(p-1)-F(p,p*p-1)
        result[p]=total
    return result


def distance(m,a,b,reps):
    f=[F(gcd(x,a)**2,a) for x,y in reps]
    g=[F(gcd(x,b)**2,b) for x,y in reps]
    assert sum(f)==sum(g)==len(reps)
    value=F()
    for x,y in reps:
        value+=F(gcd(x,a)*gcd(x,b),len(reps))
    rhs=F(gcd(a,b))
    for p,_ in valuation_factors(m):
        k=abs(dict(valuation_factors(a)).get(p,0)-dict(valuation_factors(b)).get(p,0))
        rhs*=1+F(k*(p-1),p+1)
        actual=F()
        for t,v in zip(f,g):
            ratio=t/v
            actual+=t*(dict(valuation_factors(ratio.numerator)).get(p,0)
                       -dict(valuation_factors(ratio.denominator)).get(p,0))
        assert actual/len(f)==k-F(2*p,p*p-1)*(1-F(1,p**k))
    assert value==rhs


def check(m):
    reps=sorted(set(quotient(m).values()))
    partitions={p**i:cells(reps,p**i) for p,k in valuation_factors(m) for i in range(1,k+1)}
    def E(f):
        return energy(m,reps,f,partitions)
    n=len(reps)
    roots=0
    for a,b in reps:
        f=[F(gcd(x*b-y*a,m)**2,m) for x,y in reps]
        for p,c in E(f).items():
            assert coefficient(f,p)==c
        roots+=1
    # Positive normalized tests unrelated to the matrix family.
    for j in range(1,11):
        z=[(j*i*i+i+7)%31+1 for i in range(n)]
        f=[F(t*n,sum(z)) for t in z]
        E(f)
    # Pairs of diagonal vertices, avoiding any approximation of sqrt(ab).
    divisors=[a for a in range(1,m+1) if m%a==0]
    pairs=0
    for a,b in product(divisors,repeat=2):
        if a*b//gcd(a,b)==m:
            distance(m,a,b,reps)
            pairs+=1
    special=0
    if m%2==0:
        # Split the marginal at 2 between two adjacent roots, keeping
        # the odd parts at the original root. The coefficients of the
        # entropy are (1/2)*log(9/8), those of energy (1/12)*log(2).
        for c in set(partitions[2]):
            f=[F(3,2) if v==c else F(3,4) for v in partitions[2]]
            assert coefficient(f,2)==F(-3,2) and coefficient(f,3)==1
            assert E(f)=={p:F(1,12) if p==2 else F() for p,k in valuation_factors(m)}
            special+=1
    if m%6==0:
        a,b=partitions[2],partitions[3]
        f=[1+F((int(i==a[0])*3-1)*(int(j==b[0])*4-1),8) for i,j in zip(a,b)]
        assert min(f)>0 and max(f)>1 and not any(E(f).values())
    return dict(m=m,n=n,roots=roots,diagonal_pairs=pairs,sharp_midpoints=special)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    cases=list(range(2,81))+[84,90,96,108,120,128,144,180,210] if opt.full else list(range(2,13))
    out=[check(m) for m in cases]
    print({k:sum(r[k] for r in out) for k in ("roots","diagonal_pairs","sharp_midpoints")})
    if opt.out:
        opt.out.write_text(json.dumps(out,sort_keys=True,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
