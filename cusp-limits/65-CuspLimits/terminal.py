"""Exact word tests for the terminal-word expansion and compatibility truncation."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse, json


@lru_cache(maxsize=24000)
def bottom(w):
    a,b,c,d=1,0,0,1
    for j in w:
        a,b,c,d=b,a+b*j,d,c+d*j
    return min(F(b,d),F(a+b,c+d))


@lru_cache(maxsize=24000)
def entry(w):
    return max((j+bottom(w[:r][::-1])+bottom(w[r+1:]) for r,j in enumerate(w)),
               default=F(0))


def test(w,N,counts):
    n=len(w)
    bounds={(i,j):entry(w[i:j]) for i in range(n) for j in range(i+1,n+1)}
    states={F(N),F(N+1)}|{x for x in bounds.values() if N<=x<=N+1}
    counts["words"]+=1
    for T in states:
        A=[[int(i==j) for j in range(n+1)] for i in range(n+1)]
        for (i,j),v in bounds.items():
            A[i][j]=int(v<=T)
        C=[[0]*(n+1) for i in range(n+1)]
        # Invert with the block at the right distinguished.
        for j in range(1,n+1):
            for i in reversed(range(j)):
                x=A[i][j]-sum(A[i][k]*C[k][j] for k in range(i+1,j))
                assert -1<=x<=1
                C[i][j]=x
        counts["states"]+=1
        for r in range(n):
            # For z=w[r:], D_z(w[i:r]) sums blocks crossing the first letter of z.
            terms=[A[0][i]*sum(C[i][j]*A[j][n] for j in range(r+1,n+1))
                   for i in range(r+1)]
            assert sum(terms)==A[0][n]
            counts["terminal_identities"]+=1
            if min(terms)<0:
                counts["signed_cancellations"]+=1
            if r==0 or not (A[0][r] and A[r][n]):
                continue
            # Find the first width at which a false acceptance is detected.
            last=1
            for width in range(1,max(r,n-r)+1):
                left,right=max(0,r-width),min(n,r+width)
                trunc=A[left][right]
                assert A[0][n]<=trunc<=last
                last=trunc
                counts["truncations"]+=1
                if trunc and not A[0][n]:
                    counts["misses"]+=1
                    # A minimal forbidden factor crosses the join and is longer than width.
                    candidates=[(i,j) for i in range(r) for j in range(r+1,n+1)
                                if not A[i][j] and A[i+1][j] and A[i][j-1]]
                    assert candidates and all(j-i>width for i,j in candidates)
                    counts["witnesses"]+=len(candidates)
            assert last==A[0][n]


def run(job):
    N,n,start=job
    counts=Counter()
    for tail in product(range(1,N+1),repeat=n-len(start)):
        test(start+tail,N,counts)
    return N,n,counts


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    parser.add_argument("--workers",type=int,default=2)
    args=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    cases=[(3,10),(4,9),(5,8),(6,8),(7,7),(8,7)] if args.full else [(3,6),(4,5)]
    out={x:Counter() for x in cases}
    jobs=[(N,n,start) for N,n in cases for start in product(range(1,N+1),repeat=2)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for i,(N,n,c) in enumerate(pool.map(run,jobs)):
            out[N,n].update(c)
            if i%4==0 or out[N,n]["words"]==N**n:
                print(i+1,len(jobs),N,n,out[N,n]["words"],flush=True)
    for (N,n),values in out.items():
        assert values["words"]==N**n and values["terminal_identities"]==n*values["states"]
    result=json.dumps([dict(N=N,n=n,**out[N,n]) for N,n in cases],sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(result,encoding="utf-8")
    print(result)


if __name__=="__main__":
    main()
