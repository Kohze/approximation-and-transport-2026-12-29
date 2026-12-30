"""State-dependent word checks for Joint Lagrange ratios. Standard library only."""
import argparse, json
from itertools import product
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


@lru_cache(maxsize=60000)
def interval(w):
    if not w:
        return F(0),F(1)
    lo,hi=interval(w[1:])
    return 1/(w[0]+hi),1/(w[0]+lo)


@lru_cache(maxsize=90000)
def heights(w,i):
    left=interval(w[:i][::-1])
    right=interval(w[i+1:])
    return w[i]+left[0]+right[0],w[i]+left[1]+right[1]


def mul(X,Y,m):
    a,b,c,d=X
    u,v,w,t=Y
    return ((a*u+b*w)%m,(a*v+b*t)%m,(c*u+d*w)%m,(c*v+d*t)%m)


def step(X,j,m):
    a,b,c,d=X
    return b,(a+j*b)%m,d,(c+j*d)%m


def system(m,N):
    # Compute projective classes by quotienting by the unit group.
    units=[u for u in range(m) if gcd(u,m)==1]
    classes={(p,q):min((p*u%m,q*u%m) for u in units)
             for p,q in product(range(m),repeat=2) if gcd(p,q,m)==1}
    limits={v:F(4*N-9+i%13,4) for i,v in enumerate(sorted(set(classes.values())))}
    return {col:limits[v] for col,v in classes.items()}


def chain(w,g,m,params):
    out=[]
    states=[g]
    for j in w:
        out.append(params[g[1],g[3]])
        g=step(g,j,m)
        states.append(g)
    return states,out


def check(w,m,g,params,cnt):
    n=len(w)
    states,limits=chain(w,g,m,params)
    # Independent reverse step from the final matrix.
    x=states[-1]
    back=[]
    for j in w[::-1]:
        x=mul(x,(-j,1,1,0),m)
        back.append(params[x[1],x[3]])
    assert x==g and back[::-1]==limits
    lohi=[heights(w,i) for i in range(n)]
    accepted=all(a<=t for (a,b),t in zip(lohi,limits))
    robust=all(b<=t for (a,b),t in zip(lohi,limits))
    upper=all(j<=t for j,t in zip(w,limits))
    lower=all(j+2<=t for j,t in zip(w,limits))
    assert lower<=robust<=accepted<=upper
    cnt["words"]+=1
    cnt["accepted"]+=accepted
    cnt["robust"]+=robust
    cnt["lower_digit"]+=lower
    cnt["upper_digit"]+=upper
    # Compare every split of an accepted word, including the updated state.
    if accepted:
        for i in range(1,n):
            v=w[i:]
            end,part=chain(v,states[i],m,params)
            assert end[-1]==states[-1] and part==limits[i:]
            assert all(heights(v,j)[0]<=part[j] for j in range(len(v)))
            assert all(heights(w[:i],j)[0]<=limits[j] for j in range(i))
            cnt["inherited_splits"]+=1
            if chain(v,g,m,params)[1]!=part:
                cnt["state_change"]+=1
        for i,((a,b),T) in enumerate(zip(lohi,limits)):
            if b>T:
                r=min(i,n-1-i)
                u=w[i-r:i+r+1]
                low,high=heights(u,r)
                assert low<=T<high and w[i]>=T-2
                assert chain(u,states[i-r],m,params)[1][r]==T
                cnt["centered_witnesses"]+=1
        if robust:
            # Append a safe branch sequence at the reached state.
            v=w+(1,2,1,1)
            _,tests=chain(v,g,m,params)
            assert all(heights(v,i)[1]<=t for i,t in enumerate(tests))
            cnt["extensions"]+=1


def job(data):
    m,N,n,first=data
    params=system(m,N)
    cnt=Counter()
    g=(1,first%m,0,1)
    g=step(step(g,1,m),2,m)
    for tail in product(range(1,N+1),repeat=n-1):
        check((first,)+tail,m,g,params,cnt)
    return (m,N,n),cnt


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--workers",type=int,default=2)
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    cases=([(m,7,7) for m in (2,3,4,5,6,8,10,12,15,30)]
           if opt.full else [(2,5,4),(6,5,4)])
    out={k:Counter() for k in cases}
    jobs=[(m,N,n,j) for m,N,n in cases for j in range(1,N+1)]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        for k,r in pool.map(job,jobs):
            out[k].update(r)
            print(k,out[k]["words"],flush=True)
    records=[]
    for (m,N,n),cnt in out.items():
        assert cnt["words"]==N**n
        records.append(dict(modulus=m,alphabet=N,length=n,**cnt))
    raw=json.dumps(records,indent=2,sort_keys=True)+"\n"
    if opt.out:
        opt.out.write_text(raw,encoding="utf-8")
    print(raw)


if __name__=="__main__":
    main()
