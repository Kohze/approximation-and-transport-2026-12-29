"""Direct score ambiguity tests, forced transitions and brute path checks."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement,combinations,permutations,product
from fractions import Fraction as F
from random import Random
from directions import obstruction,score,flags,finite,transition,solve

def all_block_scores(w,cnt):
    # A sorted word and a choice of cuts at descents. Every ascent
    # is a forced cut. This enumerates ordered partitions without
    # computing any test involving an exterior weight.
    n=len(w)
    seen={}
    for word in sorted(set(permutations(w))):
        val=score(word)
        fixed=[i for i in range(1,n) if word[i-1]<word[i]]
        free=[i for i in range(1,n) if word[i-1]>=word[i]]
        pref=[0]
        for x in word:pref.append(pref[-1]+x)
        for mask in range(1<<len(free)):
            cuts=sorted(fixed+[j for i,j in enumerate(free) if mask>>i&1])
            key=tuple((j,pref[j]) for j in cuts)
            if seen.setdefault(key,val)!=val:
                cnt["ambiguities"]+=1
                return True
            cnt["partitions"]+=1
    return False

def exhaustive(levels,A,cnt):
    best=None
    for v in product(*levels):
        cnt["paths"]+=1
        for (u,p),(w,q) in zip(v,v[1:]):
            if any(j==k and any(a>b for a,b in zip(C,D))
                   for j,C in u for k,D in w):break
        else:
            cnt["feasible_paths"]+=1
            L=min(F(sum(p for f,p in v[:i]),i) for i in range(A,len(v)+1))
            if best is None or L>best:best=L
    return best

def simulate(rng,cnt):
    weights=rng.choice([(-4,-1,1,2,4),(-3,-2,0,2,3),(-1,0,0,1),(-1,0,1),(-4,-2,-1,1,2,4)])
    n=len(weights)
    levels=[]
    for _ in range(rng.randint(2,7)):
        cut=tuple(j for j in range(1,n) if rng.random()<.30)
        choices=flags(weights,cut)
        v=rng.sample(choices,rng.randint(1,min(4,len(choices))))
        levels.append(v)
    A=rng.randint(1,len(levels))
    best=exhaustive(levels,A,cnt)
    got,details=finite(levels,A)
    assert got==best
    cnt["trials"]+=1
    if got is None:cnt["blocked"]+=1

def transition_scores(cnt):
    w=[-4,-1,1,2,4]
    for m in [25,50,100,200,400,800,1600]:
        runs=[[m,"-14/5"],[7*m,"-4/5"],[2*m,"21/5"],[1,0]]
        v=solve(dict(weights=w,runs=runs,cut=2))
        assert F(131,5)<=v["value"]<=F(131,5)+F(50,m)
        assert v["value"]<F(138,5) if m>=50 else True
        print("cycle",m,"finite maximum",v["value"])
        cnt["cycles"]+=1

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=5)
    cli.add_argument("--height",type=int,default=5)
    cli.add_argument("--trials",type=int,default=250)
    cli.add_argument("--seed",type=int,default=260613)
    args=cli.parse_args()
    assert __debug__
    cnt=Counter()
    for d in range(2,args.max_d+1):
        for mid in combinations_with_replacement(range(args.height+1),d-2):
            w=(0,)+mid+(args.height,)
            assert all_block_scores(w,cnt)==bool(obstruction(w)),w
            cnt["weights"]+=1
        print(d,dict(cnt))
    rng=Random(args.seed)
    for i in range(args.trials):
        simulate(rng,cnt)
        if i%5000==4999:print(dict(cnt))
    transition_scores(cnt)
    print("All checks passed.",dict(cnt),args)
