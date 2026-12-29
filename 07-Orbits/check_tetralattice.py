"""An exact check of the Conway-Sloane example in Transport-Orbits.
Matrices from Nilsson, Rowlett and Rydell, Theorem 4.2 (arXiv:2110.09457).
The same global factor 1/sqrt(12) is omitted on both sides.
"""
from collections import Counter
from itertools import product
from math import isqrt
def rows(s):
    return [(s,1,1,1),(-1,s,-1,1),(-1,1,s,-1),(-1,-1,1,s)]
def dot(u,v):
    return sum(a*b for a,b in zip(u,v))
def inner(u,v):
    return sum((i+1)*a*b for i,(a,b) in enumerate(zip(u,v)))
def vec(M,v):
    return tuple(dot(r,v) for r in M)
def residue(M):
    # MM^t = 12 I. Thus the lattice contains 12 Z^4, and membership
    # of a vector x is equivalent to M^t x = 0 mod 12.
    for i,r in enumerate(M):
        for j,q in enumerate(M):
            assert dot(r,q)==12*(i==j)
    MT=list(zip(*M))
    classes=[v for v in product(range(12),repeat=4)
             if all(u%12==0 for u in vec(MT,v))]
    # Each absolute residue orbit meets a lattice in this many classes.
    # This proves matching for every fixed tuple of actual absolute values:
    # each compatible residue has the same number of sign choices,
    # including coordinates 0 or 6 mod 12.
    return Counter(tuple(min(u,12-u) for u in v) for v in classes)
def compare(M,N):
    A=residue(M)
    B=residue(N)
    assert A==B and sum(A.values())==144
    print(len(A),"absolute residue orbits, matching all",sum(A.values()),"classes per lattice modulo 12.")
    cols=list(zip(*M))
    lengths=[inner(v,v) for v in cols]
    R=isqrt(max(lengths)//12)
    # inner(Nz,Nz) >= |Nz|^2 = 12 |z|^2.
    short=[vec(N,v) for v in product(range(-R,R+1),repeat=4)]
    options=[[v for v in short if inner(v,v)==ell] for ell in lengths]
    hits=0
    for tup in product(*options):
        if all(inner(tup[i],tup[j])==inner(cols[i],cols[j])
               for i in range(4) for j in range(i)):
            hits+=1
    print("Squared basis lengths",lengths,"candidate counts",list(map(len,options)),"Gram matches",hits)
    return hits
if __name__=="__main__":
    assert compare(rows(3),rows(3))>0
    assert compare(rows(3),rows(-3))==0
    print("Positive control passed. Nonisometry and absolute-coordinate matching verified for parameters 1,2,3,4.")
