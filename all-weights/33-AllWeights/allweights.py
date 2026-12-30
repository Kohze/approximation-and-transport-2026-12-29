"""Finite tests for the all-weights paper. Python 3.10+ standard library."""
from fractions import Fraction as F
from itertools import combinations as choose, combinations_with_replacement as repeats, permutations
from collections import Counter
import argparse
import json
from random import Random


def allocate(a,b):
    # Units 1/H. The two arrays share only their row totals.
    m,n=len(a),len(b)
    H=sum(a)
    assert H==sum(b)
    W=[[x+y for y in b] for x in a]
    order=sorted(((i,j) for i in range(m) for j in range(n)),
                 key=lambda ij:(-W[ij[0]][ij[1]],ij[0],-ij[1]))
    z=[[0]*n for _ in a]
    left=H
    for i,j in order:
        z[i][j]=min(W[i][j],left)
        left-=z[i][j]
        if not left:
            pivot=W[i][j]
            break
    c=list(map(sum,z))
    assert c[0]>a[0]
    t=[[0]*n for _ in a]
    for i,v in enumerate(c):
        for j in range(n):
            t[i][j]=min(W[i][j],v)
            v-=t[i][j]
        assert v==0
    return W,z,c,t,pivot


def assignment_patterns(m,n):
    # Enumerate injections independently of the averaging bound.
    all_p=[]
    for p in range(m+1):
        for q in range(n+1):
            if (p,q) in [(0,n),(m,0)]:
                continue
            for I in choose(range(m),p):  # missing positives
                for J in choose(range(n),q):
                    if q<=p:
                        options=[tuple(zip(rows,J)) for rows in permutations(I,q)]
                    else:
                        options=[tuple(zip(I,cols)) for cols in permutations(J,p)]
                    all_p.append((I,J,options))
    return all_p


def weights(m,n,height,counts):
    patterns=assignment_patterns(m,n)
    for a0 in repeats(range(1,height+1),m):
        for b0 in repeats(range(1,height+1),n):
            H=sum(a0)*sum(b0)
            a=[r*sum(b0) for r in reversed(a0)]
            b=[r*sum(a0) for r in b0]
            W,z,c,t,pivot=allocate(a,b)
            counts['weight_lists']+=1
            counts['tied_speeds']+=int(len(set(sum(W,[])))!=m*n)
            for I,J,options in patterns:
                base=H-sum(a[i] for i in I)-sum(b[j] for j in J)
                gain=base+max(sum(W[i][j]-t[i][j] for i,j in opt)
                              for opt in options)
                special=(I==(0,) and J==(0,) and t[0][0]==H)
                assert gain>=0 and (gain==0)==special
                counts['wedges']+=1
                counts['exceptional']+=int(special)
            # Integrate the conditional counts on all intervals between speeds.
            loss=sum(F(z[i][j],W[i][j]) for i in range(m) for j in range(n))
            upper=(sum(a)*n+sum(b)*m-H+sum(max(0,pivot-r) for r in sum(W,[])))
            assert F(upper,pivot)==m*n-loss
            grid=[F(0)]+sorted({F(1,v) for v in sum(W,[])})
            mass=-(m+n-1)*H*grid[-1]
            for x,y in zip(grid,grid[1:]):
                for i in range(m):
                    speeds=[v for v in W[i] if v*x>=1]
                    mass+=max(0,sum(speeds)-c[i])*(y-x)
                    if not speeds:
                        continue
                    p=next((k for k in range(1,len(speeds)+1)
                            if sum(speeds[:k])>=c[i]),len(speeds))
                    V=lambda k:sum((k-l-1)*v for l,v in enumerate(speeds[:k]))
                    vals=[(p-k)*c[i]+V(k+1) for k in range(p+1)]
                    assert min(vals)-V(p)==min(c[i],sum(speeds))
                    counts['zonotope_tests']+=1
            assert mass==loss-m*n


def run(height):
    counts=Counter()
    for m in range(2,5):
        for n in range(1,5):
            weights(m,n,height,counts)
    return counts

def solve(A,b):
    # Small exact linear systems.
    n=len(b)
    rows=[list(map(F,x))+[F(y)] for x,y in zip(A,b)]
    for j in range(n):
        pos=next(i for i in range(j,n) if rows[i][j])
        rows[pos],rows[j]=rows[j],rows[pos]
        u=rows[j][j]
        rows[j]=[v/u for v in rows[j]]
        for k in range(n):
            if k!=j and rows[k][j]:
                u=rows[k][j]
                rows[k]=[x-u*y for x,y in zip(rows[k],rows[j])]
    return [r[-1] for r in rows]


def power(k):
    return F(2)**k


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def history(rng,n,trial,counts):
    # One row in integer log units. The constant exponent in
    # front of each old normal accounts for the change in tilt.
    speeds=sorted(rng.randint(1,5) for _ in range(n))
    if trial%3==0:
        c=sum(speeds[:trial%n])
        counts['exact_boundaries']+=1
    else:
        c=rng.randrange(sum(speeds))
    r=next(i for i in range(1,n+1) if sum(speeds[:i])>c)
    amount=[min(s,max(0,c-sum(speeds[:j]))) for j,s in enumerate(speeds)]
    assert sum(amount)==c
    steps=2*n+5
    L=lambda l:80+max(0,l)//4
    T=lambda l:sum(L(k) for k in range(l)) if l>=0 else 80*l
    # Use one of two nodes from each pair. The integer nodes also
    # test tie cancellation among equally weighted columns.
    nodes={k:2*(k%n)+rng.randint(1,2) for k in range(-n,steps)}
    p={k:F(rng.randint(-9,9)) if k>=0 else F(0) for k in nodes}
    q={k:[F(nodes[k])**j for j in range(n)] for k in nodes}
    d=lambda k,j:power(-speeds[j]*T(k)-(1-c)*L(k))
    centers=[[F(0)]*n for _ in range(steps+1)]
    for l in range(steps):
        def normal(k):
            return [q[k][j]*d(l,j)/d(k,j) for j in range(n)]
        def error(k,x):
            return p[k]+sum(q[k][j]*(x[j]-centers[max(0,k)][j])/d(k,j)
                            for j in range(n))
        V=[normal(l-h) for h in range(n)]
        H=[]
        for j in range(n):
            col=solve([x[:j] for x in V[:j]],[-x[j] for x in V[:j]])
            row=col+[F(1)]+[F(0)]*(n-1-j)
            assert all(dot(x,row)==0 for x in V[:j])
            assert dot(V[j],row)
            H.append(row)
        y0=solve([x[:r] for x in V[:r]],
                 [-error(l-h,centers[l]) for h in range(r)])+[F(0)]*(n-r)
        assert max(map(abs,y0))<2**28
        change=[F(rng.randint(-3,3),4)*power(-t*L(l)-44) for t in amount]
        y=[y0[j]+sum(change[i]*H[i][j] for i in range(n)) for j in range(n)]
        centers[l+1]=[x+d(l,j)*y[j] for j,x in enumerate(centers[l])]
        old=[sum(change[i]*H[i][j] for i in range(r-1)) for j in range(n)]
        previous_solution=[-old[j]*d(l,j)/d(l+1,j) for j in range(n)]
        assert max(map(abs,previous_solution))<1
        exact=[centers[l+1][j]+d(l+1,j)*previous_solution[j] for j in range(n)]
        assert all(error(l-h,exact)==0 for h in range(r-1))
        counts['exact_steps']+=1
    # The raw finite center is not a path limit. Complete it using
    # the final bounded solution of the r-1 still pending equations.
    # This supplies a zero terminal condition for backward substitution.
    for k in range(steps-r+1,steps):
        assert error(k,exact)==0
        counts['pending_at_end']+=1
    for k in range(steps-r+1):
        err=error(k,exact)
        assert abs(err)<power(-c*L(k)-8),(n,speeds,r,c,k)
        counts['released_equations']+=1


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--height',type=int,default=5)
    parser.add_argument('--histories',type=int,default=180)
    args=parser.parse_args()
    counts=run(args.height)
    rng=Random(270123)
    for i in range(args.histories):
        history(rng,1+(i//3)%5,i,counts)
    print(json.dumps(dict(counts),indent=2))
