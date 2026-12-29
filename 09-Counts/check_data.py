"""Cross-check profile_data on small systems using two other formulations."""
from fractions import Fraction as F
from random import Random
from itertools import product
import argparse
from profile_data import solve
from finite_profiles import solve as old_solver
from scipy.optimize import linprog

def check(wts,data,theta):
    # Independent variables (h,c_1,...,c_d), s=1/(1+h) used to remove
    # fractions: p=(s,u_1,...,u_d), u=c/(1+h).
    # Constraints H(d)<=v mean l <= v + sum |d-u|; enumerate signs.
    n=len(wts[0][0])
    opts=[0.]
    for d,v in data:
        if v>1-sum(d): return None
        if any(v-y>sum(abs(a-b) for a,b in zip(d,e)) for e,y in data):return None
        for w,T in wts:
            if 2*(1+sum(a*b for a,b in zip(w,d)))>(1+T)*(1+sum(d)-v):return None
        if v>0: opts.append(float(v+(1-theta)*sum(d)))
    for wi,Ti in wts:
        if Ti==1: continue
        best=None
        for signs in product([-1,1],repeat=n*len(data)):
            rows=[[-1]+[1]*n,[2]+[-1]*n]
            rhs=[0,1]
            for w,T in wts:
                rows.append([float(-T-1)]+list(map(float,w)))
                rhs.append(-1)
            for i,(d,v) in enumerate(data):
                sig=signs[n*i:n*(i+1)]
                rows.append([-2]+[1+h for h in sig])
                rhs.append(float(v-1+sum(a*b for a,b in zip(sig,d))))
            res=linprog([-2]+[float(2-theta)]*n,A_ub=rows,b_ub=rhs,
                         A_eq=[[float(-Ti-1)]+list(map(float,wi))],b_eq=[-1],
                         bounds=(0,1),method="highs")
            if res.success:
                if best is None or res.fun+1<best: best=res.fun+1
            elif res.status!=2: raise ArithmeticError(res.message)
        if best is None:return None
        opts.append(best)
    return 1-max(opts)

def random_case(rng,n,known):
    def direction():
        z=[F(rng.randrange(5)) for _ in range(n)]
        return tuple(v/(sum(z)+rng.randrange(1,6)) for v in z)
    def weight():
        return tuple(F(rng.randrange(5),4) for _ in range(n))
    if known:
        cones=[]
        for _ in range(rng.randint(1,3)):
            u=direction()
            l=(1-sum(u))*F(rng.randrange(1,6),6)
            cones.append((u,l))
        def H(d):return max([0]+[l-sum(abs(a-b) for a,b in zip(u,d)) for u,l in cones])
        def val(w):
            return max([1]+[2*(1+sum(a*b for a,b in zip(u,w)))/(1+sum(u)-l)-1
                            for u,l in cones])
    else:
        def H(d): return (1-sum(d))*F(rng.randrange(6),6)
        def val(w): return F(rng.randrange(6,16),6)
    return [(w,val(w)) for w in [weight() for _ in range(rng.randint(1,3))]],[(d,H(d)) for d in [direction()]]

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=200)
    cli.add_argument("--seed",type=int,default=390225)
    args=cli.parse_args()
    rng=Random(args.seed)
    print(vars(args))
    feasible=0
    worst=0.
    for i in range(args.cases):
        orders,values=random_case(rng,1+i%2,(i//2)%2==0)
        x=solve(orders,values)
        t=F(rng.randrange(13),12)
        y=check(orders,values,t)
        if (x is None)!=(y is None): raise ValueError((orders,values,x,y))
        if x is not None:
            feasible+=1
            worst=max(worst,abs(float(x.optimum(t)[0])-y))
            if worst>1e-8: raise ValueError((orders,values,x,y,t))
        a=solve(orders)
        b=old_solver(orders)
        if (a is None)!=(b is None) or a and a.optimum(t)[0]!=b.optimum(t)[0]:
            raise ValueError((orders,a,b))
    print("All checks passed. Feasible cases",feasible,"maximum absolute error",worst)
