"""An independent grid oracle and exact certificate checks for windows.py."""
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from random import Random
from collections import Counter
import argparse
from windows import solve,audit,name,examples,states

def windows(d):
    return [(a,b) for a in range(1,d) for b in range(a,d)]

def graph(d,W,rho):
    # All-pairs longest path closure on the cut variables.
    D=[[(-1000 if i!=j else 0) for i in range(d)] for j in range(d)]
    D[-1][0]=-1
    for (a,b),t in zip(W,rho): D[a-1][b]=t
    for k,i,j in product(range(d),repeat=3):
        D[i][j]=max(D[i][j],D[i][k]+D[k][j])
    return all(D[i][i]==0 for i in range(d)) and all(D[a-1][b]==t for (a,b),t in zip(W,rho))

def cost(m,n,j):
    # Independent formula via durations at two neighbouring integer counts.
    q=F(m*j,m+n)
    p=int(q)
    t=q-p
    return (1-t)*(m-p)*(j-p)+t*(m-p-1)*(j-p-1)

def candidates(m,n,D):
    d=m+n
    W=windows(d)
    for endpoint in combinations_with_replacement(range(D+1),d-1):
        v=(0,)+endpoint
        yield [F(v[b]-v[a-1],D) for a,b in W],sum(
            F(v[j]-v[j-1],D)*cost(m,n,j) for j in range(1,d))

def check_grid(m,n,D,counts):
    d=m+n
    W=windows(d)
    grid=list(candidates(m,n,D))
    for rho in product([F(j,D) for j in range(D+1)],repeat=len(W)):
        if not graph(d,W,rho):
            ref=None
        else:
            good=[(v,e) for v,e in grid if all(x>=t for x,t in zip(v,rho))]
            costs=[min(e for v,e in good if v[i]==t) for i,t in enumerate(rho)]
            ref=(m*n-max(costs),m*n-min(e for _,e in good))
        data={"m":m,"n":n,"windows":{name(I):{"lower":str(t)} for I,t in zip(W,rho)}}
        ans=solve(data)
        audit(data,ans)
        got=(F(ans["hausdorff"]),F(ans["packing"])) if ans["feasible"] else None
        assert got==ref,(data,got,ref)
        counts["lower_boundary_cases"]+=1
        counts["checked_programs"]+=len(ans["certificates"])
        if got: counts["feasible_lower"]+=1

def general(m,n,rng,tests,counts):
    d=m+n
    W=windows(d)
    for i in range(tests):
        if i%2==0:
            # Mixtures on all allowed states with a known feasible solution
            # obtained without the simplex routine.
            vals=list(states(m,n))
            option=[]
            for _ in range(3):
                raw=[rng.randrange(7) for _ in vals]
                tot=sum(raw)+1
                option.append([sum((F(s,tot) for s,(u,v) in zip(raw,vals) if a<=u<=v<=b),F(0)) for a,b in W])
            specs={name(I):{"lower":str(min(p[j] for p in option)),"upper":str(max(p[j] for p in option))}
                   for j,I in enumerate(W) if rng.random()<0.45}
        else:
            specs={}
            for I in W:
                if rng.random()>0.33: continue
                a,b=sorted([F(rng.randrange(8),7) for _ in range(2)])
                specs[name(I)]={rng.choice(["lower","min"]):str(a),rng.choice(["upper","max"]):str(b)}
        data={"m":m,"n":n,"windows":specs}
        ans=solve(data)
        audit(data,ans)
        if i%2==0: assert ans["feasible"]
        counts["two_sided_cases"]+=1
        counts["checked_programs"]+=len(ans["certificates"])
        if ans["feasible"]: counts["feasible_two_sided"]+=1

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--max-d",type=int,default=7)
    cli.add_argument("--trials",type=int,default=6)
    cli.add_argument("--seed",type=int,default=181206)
    args=cli.parse_args()
    assert __debug__ and args.max_d>=5
    counts=Counter()
    for example,ref in zip(examples(),[(2,F(9,4)),(F(5,2),F(5,2)),None]):
        ans=solve(example)
        audit(example,ans)
        got=(F(ans["hausdorff"]),F(ans["packing"])) if ans["feasible"] else None
        assert got==ref
    for d,D in [(2,8),(3,5),(4,2),(5,1)]:
        for m in range(1,d):
            check_grid(m,d-m,D,counts)
            print("exhaustive",m,d-m,D,dict(counts),flush=True)
    rng=Random(args.seed)
    for d in range(3,args.max_d+1):
        for m in range(1,d):
            general(m,d-m,rng,args.trials,counts)
            print("mixed",m,d-m,dict(counts),flush=True)
    print("All checks passed.",args)
