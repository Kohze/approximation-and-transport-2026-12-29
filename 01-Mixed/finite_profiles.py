"""Exact feasibility and dimension for a finite set of weighted observations.

The coordinates are indexed by any distinct finite list of primes. Inputs
are exact integers, strings or Fractions. This vertex enumeration is for
small examples. It deliberately avoids rounding singular faces.
"""
from fractions import Fraction as F
from itertools import combinations
from dataclasses import dataclass

def rational(value):
    if isinstance(value, float):
        raise TypeError("Pass exact input such as '1/3' instead of float.")
    return F(value)

def dot(x, y):
    if len(x) != len(y):
        raise ValueError("dimension mismatch")
    return sum((u*v for u,v in zip(x,y)), F(0))

def intersection(rows):
    """Solve a square system exactly, returning None on dependence."""
    n=len(rows)
    a=[[*v,b] for v,b in rows]
    if any(len(r)!=n+1 for r in a):
        raise ValueError("nonsquare")
    for j in range(n):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None:
            return None
        a[k],a[j]=a[j],a[k]
        a[j]=[z/a[j][j] for z in a[j]]
        for k in range(n):
            if k!=j and a[k][j]:
                a[k]=[u-a[k][j]*v for u,v in zip(a[k],a[j])]
    return tuple(r[-1] for r in a)

def line(pair):
    """Intercept and slope of the proposed harmonic spectrum of one pair."""
    a,*b=pair
    B=sum(b,F(0))
    return (2-2*B)/(1+a), B/(1+a)

def score(pair,theta):
    i,j=line(pair)
    return i+j*theta

@dataclass(frozen=True)
class Faces:
    observations: tuple
    # Values equal to one only constrain the other faces.
    vertices: tuple

    def optimum(self, theta=1):
        """Return the value and one realizing pair per active observation."""
        t=rational(theta)
        if not 0<=t<=1:
            raise ValueError("theta outside [0,1]")
        winners=tuple(max(v,key=lambda x:score(x,t)) for v in self.vertices)
        return min((score(x,t) for x in winners),default=F(1)), winners

    def segments(self):
        """Piecewise affine envelope. Include every switch, then coalesce."""
        lines=set(line(x) for v in self.vertices for x in v)
        cuts={F(0),F(1)}
        for (c,d),(e,f) in combinations(lines,2):
            if d!=f:
                u=(e-c)/(d-f)
                if 0<u<1:
                    cuts.add(u)
        cuts=sorted(cuts)
        out=[]
        for l,r in zip(cuts,cuts[1:]):
            yl,_=self.optimum(l)
            yr,_=self.optimum(r)
            m=(yr-yl)/(r-l)
            c=yl-m*l
            if out and out[-1][2:]==(c,m):
                out[-1]=(out[-1][0],r,c,m)
            else:
                out.append((l,r,c,m))
        return out

def solve(data):
    """data = iterable of (weight vector, measured exponent). None = impossible."""
    obs=tuple((tuple(map(rational,w)),rational(y)) for w,y in data)
    if not obs:
        return Faces((),())
    d=len(obs[0][0])
    if any(len(w)!=d or any(z<0 or z>1 for z in w) for w,_ in obs):
        raise ValueError("use weight vectors in a common unit cube")
    if any(y<1 for w,y in obs):
        return None
    caps=[((F(1),*w),y) for w,y in obs]
    inequalities=list(caps)
    for i in range(d+1):
        inequalities.append((tuple(F(-int(i==j)) for j in range(d+1)),F(0)))
    inequalities.append(((F(0),)+(F(1),)*d,F(1)))
    faces=[]
    for row in caps:
        if row[1]==1:
            continue
        vertices=set()
        for basis in combinations([r for r in inequalities if r!=row],d):
            pair=intersection([row,*basis])
            if pair and all(dot(v,pair)<=b for v,b in inequalities):
                vertices.add(pair)
        if not vertices:
            return None
        faces.append(tuple(sorted(vertices)))
    return Faces(obs,tuple(faces))

if __name__=="__main__":
    import argparse,json
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("data",nargs="?",default='[[[0,0],1],[[1,0],"3/2"],[[0,1],"3/2"]]',
                     help="JSON observations with rational strings, e.g. the default example")
    args=cli.parse_args()
    faces=solve(json.loads(args.data,parse_float=F))
    if faces is None:
        print("Infeasible")
    else:
        for name,t in (("Hausdorff",1),("Fourier, full mass",0)):
            val,pairs=faces.optimum(t)
            print(name, str(val), "witnesses", [tuple(map(str,x)) for x in pairs])
        for l,r,c,m in faces.segments():
            print(f"{l} <= theta <= {r}    D(theta) = {c} + ({m}) theta")
