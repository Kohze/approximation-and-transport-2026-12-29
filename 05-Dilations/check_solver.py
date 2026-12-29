"""Generate strict rational spectra, solve the linear tests and reconstruct periods."""
from dilation import *
import random, time

def generate(d,rng,extreme):
    t=F(rng.randrange(1,101),rng.choice([1,10,100,1000]))
    out=[]
    for i in range(1,d):
        out.append((d+t)/i)
        if i==d-1:break
        lo=i*(d-i-1)*t/((d-i)*(i+1)+t)
        if extreme:
            f=F(1,rng.choice([100,1000,10000]))
            if rng.randrange(2): f=1-f
        else:f=F(rng.randrange(1,100),100)
        t=lo+(t-lo)*f
    return tuple(out)

def test(V,ms):
    assert valid(V)
    d=len(V)+1
    lower=max(i*(v-1)/(d-i) for i,v in enumerate(V,1))
    goal,w,(f,x,L)=optimum(V,ms)
    assert goal>=lower
    if w is None:
        w=model_at(f,x,L,goal+(goal-1)/1000,ms)
        assert w is not None
        kind="open"
    else:kind="separate" if goal==lower else "joint"
    from direct import classification
    analytical=classification(V)
    if analytical is not None:assert (goal,kind!="open")==analytical
    if all(V[i-1]>d-i+1 for i in range(2,d)):assert kind=="separate"
    n=sum(1 for _ in path(V,w))
    return kind,goal,lower,n

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=10)
    cli.add_argument("--d",type=int,nargs="+",default=[3,4,5])
    cli.add_argument("--seed",type=int,default=712612)
    cli.add_argument("--timeout",type=int,default=60000)
    args=cli.parse_args()
    rng=random.Random(args.seed)
    print("Z3",z.get_version_string(),vars(args),flush=True)
    for d in args.d:
        t=time.monotonic()
        counts=Counter()
        moves=0
        for j in range(args.cases):
            V=generate(d,rng,j%2)
            try:k,g,l,n=test(V,args.timeout)
            except Exception:
                print("case",j,"V",*V,flush=True)
                raise
            counts[k]+=1
            moves+=n
            if k!="separate" and counts[k]<=5:print("case",j,k,g,"lower",l,"V",*V,flush=True)
            if (j+1)%10==0 or j+1==args.cases:print("d",d,j+1,dict(counts),moves,"moves",round(time.monotonic()-t,1),"seconds",flush=True)
