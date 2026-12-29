"""Independent finite tests for products of primes. Masks index subsets."""
from fractions import Fraction as F
from itertools import combinations
from finite_profiles import dot,intersection,solve

def members(mask,n):
    return [i for i in range(n) if (mask>>i)&1]

def costs(delta):
    """Minimum-mass programs on each subset, solved by rational vertices."""
    n=len(delta).bit_length()-1
    assert len(delta)==1<<n
    if delta[0]!=0 or any(not 0<=z<=1 for z in delta):
        return None
    out=[]
    for S in range(1,len(delta)):
        I=members(S,n)
        if any(delta[S^(1<<i)]>delta[S] for i in I):
            return None
        if not delta[S]: continue
        tests=[]
        U=S
        while U:
            tests.append((tuple(F((U>>i)&1) for i in I),F(delta[S]-delta[S^U])))
            U=(U-1)&S
        # The singleton tests already imply nonnegativity.
        vertices=[]
        for system in combinations(tests,len(I)):
            b=intersection(system)
            if b and all(dot(b,row)>=z for row,z in tests):
                vertices.append(b)
        opt=min(vertices,key=sum)
        if sum(opt)>1:
            return None
        out.append((S,sum(opt),opt))
    return out

def value(delta,t,theta):
    hits=costs(delta)
    if hits is None: return None
    return min([F(2,1+t)]+[(2-(2-theta)*B)/(1+t+delta[s]-B) for s,B,_ in hits])

def compare(delta,t):
    n=len(delta).bit_length()-1
    given=[(tuple((S>>i)&1 for i in range(n)),t+y) for S,y in enumerate(delta)]
    general=solve(given)
    result=costs(delta)
    assert (result is None)==(general is None),(t,delta,result,general)
    if result is None: return False
    for theta in [F(0),F(1,3),F(4,5),F(1)]:
        assert value(delta,t,theta)==general.optimum(theta)[0],(delta,t,theta)
    return True

def experiment(trials):
    from itertools import product
    from random import Random
    rng=Random(31129)
    pairs=feasible=0
    for a,b,c in product(range(11),repeat=3):
        data=[0,F(a,10),F(b,10),F(c,10)]
        ok=compare(data,F(1+rng.randrange(10),1))
        assert ok==(max(a,b)<=c and 2*c<=10+a+b)
        if ok and c:
            assert costs(data)[-1][1]==F(max(c,2*c-a-b),10)
        pairs+=1
        feasible+=int(ok)
    print("Two primes",pairs,"cases and",feasible,"feasible",flush=True)
    successes=0
    for j in range(trials):
        # Alternate a completely unconstrained monotone table and a table
        # produced by a maximum of feasible planes with rational coordinates.
        if j%2==0:
            data=[F(0)]
            for s in range(1,8):
                lo=max(data[s^(1<<i)] for i in members(s,3))
                data.append(F(rng.randint(int(15*lo),15),15))
        else:
            planes=[]
            for _ in range(rng.randrange(1,6)):
                b=[rng.randrange(8) for _ in range(3)]
                a=F(rng.randrange(7),8)
                planes.append((a,[F(v,max(10,sum(b))) for v in b]))
            data=[max([F(0)]+[sum(b[i] for i in members(s,3))-a for a,b in planes])
                  for s in range(8)]
        ok=compare(data,F(rng.randrange(5,21),5))
        if j%2: assert ok
        successes+=int(ok)
        if j%250==249: print("Three primes",j+1,"cases and",successes,"feasible",flush=True)
    for r in range(1,5):
        h=[F(0)]*((1<<r)-1)+[F(1,r)]
        assert costs(h)[0][1]==1
        assert value(h,1,F(1))==F(r,r+1)
        assert value(h,1,F(0))==0
        assert costs(h[:-1]+[F(1,r)+F(1,100)]) is None
    print("Subset and full weighted programs agree. Hidden-gain endpoints passed.",flush=True)

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--trials",type=int,default=250)
    args=parser.parse_args()
    experiment(args.trials)
