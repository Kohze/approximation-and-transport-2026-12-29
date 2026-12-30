"""Direct optimizer over ordered integer paths, independent of the clipping
inequality. Each step raises a terminal portion of an equal block by one.
At a node no move may pass the first strict cut above the incoming block.
The last node is tied. Observations may occur within a step.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import product,combinations_with_replacement
from math import lcm
import random
from heights import water,spread,lowspread

def reference(rows,d):
    D=lcm(*range(1,d+1))
    bound=[0]
    value=0
    integral=True
    for H,x,c in rows:
        w=water(x,c,D)
        integral=integral and all(t%D==0 for t in w)
        for t in range(1,H*d+1):
            bound.append(value+lowspread(w,min(sum(w),t*D),D))
        value+=spread(w)*D
        assert bound[-1]==value
    return D*D,bound,integral

def possible(row,last,limit):
    d=len(row)
    cap=last
    while cap+1<d and row[cap+1]==row[last]:cap+=1
    for i in range(d):
        if i>cap or row[i]>=limit:break
        j=i
        while j+1<d and row[j+1]==row[i]:j+=1
        assert j<=cap
        yield i,j,row[:i]+tuple(z+1 for z in row[i:j+1])+row[j+1:]

def allowed(x,y,t,k,requests):
    for q,r,c in requests:
        if t<=q<=t+k:
            if any(abs((t+k-q)*a+(q-t)*b-k*e)>k*c for a,b,e in zip(x,y,r)):
                return False
    return True

def minimum(rows,d,cnt):
    H=sum(h for h,x,c in rows)
    N=H*d
    requests=[];s=0
    for h,x,c in rows:
        r=tuple(a+s for a in x)
        requests.append((sum(r),r,c))
        s+=h
    layers=[{} for _ in range(N+1)]
    layers[0][((0,)*d,d-1)]=0
    edges={}
    for t,layer in enumerate(layers[:-1]):
        for key,z in layer.items():
            x,j=key
            edges[key]=[]
            for i,l,y in possible(x,j,H):
                k=l-i+1
                if not allowed(x,y,t,k,requests):continue
                dest=(y,l)
                edges[key].append((i,k,dest))
                new=z+i*k
                if new<layers[t+k].get(dest,N*d+1):
                    layers[t+k][dest]=new
                cnt["edges"]+=1
    viable=set(layers[N])
    assert viable
    best=[N*d+1]*(N+1)
    for t in range(N-1,-1,-1):
        for key,z in layers[t].items():
            for i,k,dest in edges[key]:
                if dest not in viable:continue
                viable.add(key)
                for j in range(k+1):
                    best[t+j]=min(best[t+j],z+i*j)
    cnt["nodes"]+=sum(map(len,layers))
    cnt["viable"]+=len(viable)
    return best

def check(rows,d,cnt):
    price=minimum(rows,d,cnt)
    D,bound,integral=reference(rows,d)
    assert len(price)==len(bound)
    for t,(actual,expected) in enumerate(zip(price,bound)):
        assert D*actual>=expected,(d,rows,t,actual,expected,D)
        if integral:
            assert D*actual==expected,(d,rows,t,actual,expected,D)
            cnt["exact_times"]+=1
        if D*actual>expected:cnt["strict_grid"]+=1
    cnt["tested_times"]+=len(price)
    cnt["integral"]+=int(integral)
    cnt["instances"]+=1

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=4)
    cli.add_argument("--trials",type=int,default=24)
    cli.add_argument("--seed",type=int,default=232322)
    args=cli.parse_args()
    assert __debug__
    cnt=Counter()
    for d in range(2,args.max_d+1):
        states=[(2,x,c) for x in combinations_with_replacement(range(3),d) for c in [0,1]]
        for rows in product(states,repeat=2):
            check(rows,d,cnt)
        print(d,dict(cnt),flush=True)
    rng=random.Random(args.seed)
    for j in range(args.trials):
        d=rng.randrange(2,7)
        rows=[]
        for _ in range(rng.randrange(1,4)):
            H=rng.randrange(1,5)
            x=sorted(rng.choices(range(H+1),k=d))
            rows.append((H,x,rng.randrange(H)))
        check(rows,d,cnt)
        if j%100==99:print("random",j+1,dict(cnt),flush=True)
    print("All checks passed.",dict(cnt),args)
