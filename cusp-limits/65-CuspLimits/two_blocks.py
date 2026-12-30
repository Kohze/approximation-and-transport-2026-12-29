"""Additional independent tests of the two marked blocks in the renewal proof."""
from terminal import entry
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json,argparse
from pathlib import Path


def check(w,N,cnt):
    n=len(w)
    bounds=[[entry(w[i:j]) if i<=j else None for j in range(n+1)] for i in range(n+1)]
    states={F(N),F(N+1)}|{x for row in bounds for x in row if x and N<=x<=N+1}
    cnt["words"]+=1
    for T in states:
        A=[[int(x is not None and x<=T) for x in row] for row in bounds]
        C=[[0]*(n+1) for i in range(n+1)]
        for i in reversed(range(n)):
            for j in range(i+1,n+1):
                C[i][j]=A[i][j]-sum(C[i][k]*A[k][j] for k in range(i+1,j))
        cnt["states"]+=1
        for ell in range(1,n//2+1):
            # Mark positions ell and n-ell+1 in one-based numbering.
            same=sum(A[0][i]*C[i][j]*A[j][n]
                     for i in range(ell) for j in range(n-ell+1,n+1))
            left={r:sum(A[0][i]*C[i][r] for i in range(ell))
                  for r in range(ell,n-ell+1)}
            right={s:sum(C[s][j]*A[j][n] for j in range(n-ell+1,n+1))
                   for s in range(ell,n-ell+1)}
            separate=sum(l*A[r][s]*q for r,l in left.items()
                         for s,q in right.items() if r<=s)
            assert separate+same==A[0][n]
            cnt["identities"]+=1
            if same:
                cnt["same_block_correction"]+=1
            if same<0:
                cnt["negative_correction"]+=1


def main():
    if not __debug__:
        raise SystemExit("Assertions required.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    cases=[(3,8),(4,7),(5,6),(6,5),(7,5),(8,5)] if opt.full else [(3,5),(4,4)]
    results=[]
    for N,n in cases:
        counts=Counter()
        for w in product(range(1,N+1),repeat=n):
            check(w,N,counts)
        assert counts["words"]==N**n
        results.append(dict(N=N,n=n,**counts))
        print(results[-1],flush=True)
    if opt.out:
        opt.out.write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
