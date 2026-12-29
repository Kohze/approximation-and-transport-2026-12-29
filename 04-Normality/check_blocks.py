"""Finite controls for Sharp-Decay.tex. Uses only Python's standard library."""
from fractions import Fraction as F
from math import gcd, prod, pi, sin, log, ceil
from cmath import exp
from itertools import product

def factor(n):
    v={}
    for p in range(2,n+1):
        while n%p==0:
            v[p]=v.get(p,0)+1
            n//=p
        if n==1: break
    return v

def valuation_parameters():
    count=0
    for b in range(2,38):
        v=factor(b)
        for d in range(2,46):
            a=factor(d)
            for k in (1,2,3,7,16,30):
                M=b**k
                if v.keys() <= a.keys():
                    e=max(F(v[p],a[p]) for p in v)
                    j=ceil(k*e)
                    assert pow(d,j,M)==0 and pow(d,j-1,M)!=0
                    g=max(v,key=lambda p:F(v[p],a[p]))
                    assert d**(k*v[g]) >= b**(k*a[g])
                else:
                    p=next(iter(v.keys()-a.keys()))
                    assert pow(d,125,p)!=0
                count+=1
    assert 2**2 < 6 < 2**3 < 10
    print('Divisibility and threshold cases',count)

def residues():
    count=0
    for b in range(2,21):
        rad=prod(factor(b))
        for k in range(1,5):
            M=b**k
            unit=[i for i in range(M) if gcd(i,M)==1]
            assert all(gcd((j+rad)%M,M)==1 for j in unit)
            for d in (2,3,6,10,12,17):
                for h in (1,2,3,5,12):
                    # Enumerate the congruence, then check both proof branches.
                    missing=next((p for p in factor(b) if d%p),None)
                    for i in range(2,21):
                        for j in range(1,i):
                            l=h*(d**i-d**j)
                            if l%(M//rad): continue
                            if missing is None:
                                for p,v in factor(b).items():
                                    assert j*factor(d)[p]>=k*v-1-factor(h).get(p,0)
                            else:
                                power=k*factor(b)[missing]-1-factor(h).get(missing,0)
                                if power>0:
                                    assert pow(d,i-j,missing**power)==1
                            count+=1
    print('Resonant pairs checked',count)

def digit_products():
    worst=0.
    count=0
    for b in range(2,14):
        laws=[[F(1,b)]*b, [F(3,2*b),F(1,2*b)]+[F(1,b)]*(b-2)]
        alpha=min(p[0]*p[1] for p in laws)/4
        for p in laws:
            assert sum(p)==1 and 4*alpha*(1-alpha)<=2*p[0]*p[1]
            for j in range(1025):
                x=j/1024
                phi=sum(float(v)*exp(-2j*pi*i*x) for i,v in enumerate(p))
                bound=1-float(4*alpha*(1-alpha))*sin(pi*x)**2
                worst=max(worst,abs(phi)-bound)
                assert abs(phi)<=bound+1e-12
                count+=1
    print('Digit factor inequalities',count,'max positive floating discrepancy',worst)

def digit_mass():
    count=0
    for b in (2,3,4,5):
        prob=[F(3,2*b),F(1,2*b)]+[F(1,b)]*(b-2)
        for k in range(1,7):
            M=b**k
            cutoff=ceil(k*(prob[0]+F(1,b))/2)
            cells=[prod(prob[j] for j in v) if v.count(0)>=cutoff else F(0)
                   for v in product(range(b),repeat=k)]
            mass=sum(cells)
            assert mass>0 and len(cells)==M
            heights=[u*M/mass for u in cells]
            assert sum(heights)==M
            variation=sum(abs(u-v) for u,v in zip(heights,heights[1:]+heights[:1]))*M
            assert variation<=2*M*M
            count+=len(cells)
    print('Conditional block cells with exact mass and variation checks',count)

def weights():
    # Finite examples of disjoint bands. No huge powers need be constructed.
    count=0
    for t,b in product([F(101,100),F(3,2),F(2),F(11)],(2,3,6,12,17,100)):
        r=int(2*(t+3))+1
        for j in range(1,128):
            assert (t+3)*r**j<F(1,2)*r**(j+1)
            count+=1
    print('Consecutive disjoint frequency band pairs',count)

def cutoffs():
    # Direct rational interval intersections for t=2 and c=1.
    # Centers lie between (1+1/3)/P^3 and (1+2/3)/P^3 to the right.
    total,coincident,nonempty=0,0,0
    for P in [4,8,9,16,25,27,32,36,49,64,81,125]:
        unit=[j for j in range(P) if gcd(j,P)==1]
        left=F(4,3*P**3)
        right=F(5,3*P**3)
        for q in range(2,181):
            radius=F(q+1,q**4)
            H=2*q*P*(F(1,P**3)+F(1,q**3))
            hit=0
            length=F(0)
            for j in unit:
                a=F(j,P)+left
                b=F(j,P)+right
                z0=q*j//P
                # A center interval can have no omitted neighboring numerator.
                assert q*(a-radius)>z0-2 and q*(b+radius)<z0+8
                for z in range(z0-1,z0+8):
                    det=abs(q*j-P*z)
                    if det>H: continue
                    u=min(b,F(z,q)+radius)-max(a,F(z,q)-radius)
                    if not det:
                        coincident+=1
                        assert u<=0
                    elif u>0:
                        hit+=1
                        length+=u
            assert hit<=2*H
            assert length<=2*H*min(right-left,2*radius)
            # Normalize by total mass of a uniform density on the child tubes.
            assert length/((right-left)*len(unit))<=F(1000,q**2)
            total+=1
            nonempty+=bool(hit)
    print('Cutoff grid-denominator pairs',total,'nonempty',nonempty,
          'excluded coincidences',coincident)

if __name__=='__main__':
    cutoffs()
    valuation_parameters()
    residues()
    digit_products()
    digit_mass()
    weights()
    print('Finite checks passed.')
