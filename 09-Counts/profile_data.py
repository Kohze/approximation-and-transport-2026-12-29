"""Exact finite tests for grid profiles and mixed orders.
Run within the complete collection. Small dimension only, no LP package.
"""
from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"01-Mixed"))
from finite_profiles import dot,intersection,rational,Faces

def pair(d,l):
    # Return mark (h,c) from a positive contact.
    r=(1+sum(d,F())-l)/2
    if not (0<r<=1 and sum(d,F())<=r and l>0):
        raise ArithmeticError((d,l,r))
    return (1/r-1,*(v/r for v in d))

def solve(orders,values=()):
    """orders: (w,T) pairs, nonempty. values: (d,H(d)) pairs.
    All coordinates refer to the same finite list of primes.
    A feasible Faces object has optimum(theta) and segments().
    """
    def parse(data):
        return tuple((tuple(map(rational,u)),rational(y)) for u,y in data)
    orders,values=parse(orders),parse(values)
    if not orders: raise ValueError("specify at least one weighted order")
    n=len(orders[0][0])
    if any(len(w)!=n or any(x<0 or x>1 for x in w) for w,y in orders+values):
        raise ValueError("use vectors of equal lengths in the unit cube")
    if any(T<1 for w,T in orders) or any(v<0 or v>1-sum(d,F()) for d,v in values):
        return None
    caps=[(1-2/(1+T),tuple(1-2*z/(1+T) for z in w)) for w,T in orders]
    for d,v in values:
        if any(v>c+dot(w,d) for c,w in caps): return None
        if any(v>u+sum(abs(x-y) for x,y in zip(d,e)) for e,u in values): return None
    cuts=[sorted({F(0),F(1)}|{d[j] for d,v in values}) for j in range(n)]
    intervals=[list(zip(c,c[1:])) for c in cuts]
    active=[]
    for i,((_,T),(a,w)) in enumerate(zip(orders,caps)):
        if T==1: continue
        base=[(tuple(w[j]+1 for j in range(n)),1-a)]
        for k,(b,y) in enumerate(caps):
            if k!=i: base.append((tuple(u-v for u,v in zip(w,y)),b-a))
        verts=set()
        for cell in product(*intervals):
            if sum(lo for lo,hi in cell)>1: continue
            rows=base.copy()
            for j,(lo,hi) in enumerate(cell):
                e=tuple(F(k==j) for k in range(n))
                rows.extend([(e,hi),(tuple(-x for x in e),-lo)])
            for d,v in values:
                sig=tuple(F(1 if lo>=x else -1) for (lo,hi),x in zip(cell,d))
                rows.append((tuple(u-y for u,y in zip(w,sig)),v-a-dot(sig,d)))
            for eq in combinations(rows,n):
                z=intersection(eq)
                if z is None or any(dot(L,z)>rhs for L,rhs in rows): continue
                verts.add(pair(z,a+dot(w,z)))
        if not verts: return None
        active.append(tuple(sorted(verts)))
    for d,v in values:
        if v>0: active.append((pair(d,v),))
    return Faces((orders,values),tuple(active))

if __name__=="__main__":
    W=[((0,0),1),((1,0),2),((0,1),2)]
    for middle in ["0","1/8","1/4","1/2","3/4"]:
        ans=solve(W,[(("1/4","1/4"),middle)])
        print(middle,ans.segments() if ans is not None else "infeasible")
    for value in ["0","1/10","1/6","1/3"]:
        ans=solve([((1,0),"3/2")],[((0,0),value)])
        print("origin",value,ans.segments() if ans is not None else "infeasible")
