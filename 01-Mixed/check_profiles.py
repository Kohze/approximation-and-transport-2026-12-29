"""Independent LP comparison, plus exact tests for degeneracies and endpoints."""
from finite_profiles import F,solve,dot
from itertools import product
from random import Random
import numpy as np
from scipy.optimize import linprog

def lp(data,t):
    # Transform y=1/(1+a), v=b/(1+a) independently of vertex enumeration.
    # A row a+w.b <= T becomes - (1+T)y + w.v <= -1.
    d=len(data[0][0])
    rows=[[-float(1+z),*map(float,w)] for w,z in data]
    vals=[]
    for i,(_,z) in enumerate(data):
        if z==1: continue
        r=linprog([-2.]+[float(2-t)]*d,A_ub=rows+[[-1.]+[1.]*d],
                  b_ub=[-1.]*len(rows)+[0.],A_eq=[rows[i]],b_eq=[-1.],
                  bounds=[(0.,1.)]+[(0.,None)]*d,method="highs")
        if r.status==2:
            return None
        if not r.success:
            raise RuntimeError(r.message)
        vals.append(-r.fun)
    return min(vals,default=1.)

def test_endpoints():
    n=0
    for t,b,c,k in product([1,F(5,4),2,7],range(7),range(7),[0,1,2,3,4]):
        d,e=F(b,6), F(c,6)
        data=[((0,0),t),((1,0),t+d),((0,1),t+e)]
        faces=solve(data)
        theta=F(k,4)
        assert faces is not None
        assert faces.optimum(theta)[0]==(2-(2-theta)*max(d,e))/(1+t)
        n+=1
    print(n,"checks of the all-prime formula on two coordinates",flush=True)
    assert solve([((0,),1),((1,),3)]) is None
    assert solve([((1,),2),((1,),1)]) is None
    assert solve([((0,),1),((F(1,2),),F(3,2)),((1,),F(3,2))]) is None
    assert solve([((),3)]).optimum()[0]==F(1,2)
    assert solve([((0,0),1),((1,1),1)]).optimum()[0]==1
    assert solve([((0,),1),((1,),2)]).optimum(0)[0]==0
    for s,expected in [(F(3,2),F(3,4)),(2,F(1,2))]:
        assert solve([((0,0),1),((1,0),F(3,2)),((0,1),F(3,2)),((1,1),s)]).optimum()[0]==expected
    print("Inconsistent rows, ties, maximal gap and joint-prime examples passed",flush=True)

def cases(seed):
    rng=Random(seed)
    while True:
        d=rng.choice([1,2,2,3])
        m=rng.randint(2,5)
        weights=[tuple(F(rng.randrange(5),4) for _ in range(d)) for _ in range(m)]
        if rng.randrange(3)==0: weights[0]=(F(0),)*d
        pairs=[]
        for _ in range(rng.randint(1,4)):
            z=[rng.randrange(6) for _ in range(d)]
            b=tuple(F(v,max(5,sum(z))) for v in z)
            pairs.append((F(rng.randrange(3,13),6),b))
        data=[(w,max([F(1)]+[a+dot(w,b) for a,b in pairs])) for w in weights]
        if rng.randrange(4)==0: data[-1]=(weights[-1],data[-1][1]+F(1,8))
        yield data

def crosscheck(total):
    feasible=segments=0
    first_turn=first_up=False
    for j,data in zip(range(1,total+1),cases(29122026)):
        faces=solve(data)
        for t in (F(0),F(1,3),F(1)):
            ref=lp(data,t)
            assert (ref is None)==(faces is None), (j,data,ref,faces)
            if ref is None: break
            v,winning=faces.optimum(t)
            assert abs(float(v)-ref)<1e-8,(j,data,t,ref,v)
            for w,y in data:
                assert max([F(1)]+[dot((F(1),*w),x) for x in winning])==y
        if faces is None: continue
        feasible+=1
        pieces=faces.segments()
        segments+=len(pieces)
        for l,r,c,m in pieces:
            assert faces.optimum((l+r)/2)[0]==c+m*(l+r)/2
        if len(pieces)>1 and not first_turn:
            first_turn=True
            print("Example with a corner",j,data,pieces,flush=True)
        if any(a[-1]<b[-1] for a,b in zip(pieces,pieces[1:])) and not first_up:
            first_up=True
            print("Example with increasing slopes",j,data,pieces,flush=True)
    print(total,"sampled systems,",feasible,"feasible,",segments,"affine pieces. LP comparisons passed.",flush=True)

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--cases",type=int,default=1000)
    args=parser.parse_args()
    test_endpoints()
    crosscheck(args.cases)
