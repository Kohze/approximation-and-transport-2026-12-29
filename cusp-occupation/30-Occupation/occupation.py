"""Finite schedule checks for Cusp occupation and rigidity."""
import argparse
import json
from math import log,ceil,exp,floor
from random import Random


def window(rng):
    # Work in log scale for powers far beyond ordinary time horizons.
    z=rng.uniform(32,300)
    x=exp(z)
    W=x/z
    n=ceil(z)
    p=rng.choice([rng.random(),1,0])
    weights=[rng.expovariate(1) for _ in range(n)]
    if rng.random()<0.5:
        weights=[0]*n
        weights[rng.randrange(n)]=1
    s=sum(weights)
    target=[p*W*i/s for i in weights]
    lengths=[min(x/z**4,max(z*z,exp((i+0.5)*z/n))) for i in range(n)]
    completed=[floor(t/L)*L for t,L in zip(target,lengths)]
    # Allow floating point rounding in sums with very large terms.
    error=sum(abs(v-u) for u,v in zip(target,completed))
    assert error <= n*x/z**4+1e-12*W
    assert min(lengths)>=z*z and max(lengths)<=x/z**4
    for i,L in enumerate(lengths):
        assert abs(log(L)/z-(i+0.5)/n)<=4*log(z)/z+1e-12
        lower=0.1*L/log(L)
        upper=4*L
        assert lower>1 and lower<upper
    return n


def schedule(rng):
    # Work in units of one short step. A deep visit can occur only
    # after a trigger. The next k locations after each trigger are
    # disjoint from compact visits. The final k locations are a tail.
    k=rng.randint(2,25)
    N=rng.randint(300,1300)
    triggers={rng.randrange(N) for _ in range(rng.randint(0,N//3))}
    excluded=set()
    for i in triggers:
        excluded.update(range(i,min(N,i+k)))
    compact={i for i in range(N) if i not in excluded and rng.random()<0.9}
    deep={i for i in triggers if rng.random()<0.8}
    short=set()
    long=set()
    i=0
    while i<N:
        if i in triggers and i+k<=N:
            long.update(range(i,i+k))
            i+=k
        else:
            short.add(i)
            i+=1
    assert compact<=short
    assert len(deep-long)<=k
    assert len(long)+len(short)==N
    r=rng.uniform(0.001,0.009)
    mean=rng.uniform(-1,1)
    vals={j:rng.uniform(-1,1) if rng.random()<0.35 else mean for j in short}
    bad={j for j in compact if abs(vals[j]-mean)>2*r}
    discrepancy=abs(sum(vals.values())-len(short)*mean)
    assert discrepancy<=2*r*N+2*len(bad)+2*len(short-compact)
    return N,len(bad)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=20000)
    args=parser.parse_args()
    rng=Random(170533)
    bins=steps=detected=0
    for _ in range(args.trials):
        bins+=window(rng)
        n,b=schedule(rng)
        steps+=n
        detected+=b
    print(json.dumps(dict(trials=args.trials,depth_bins=bins,
        short_grid_slots=steps,marked=detected),indent=2))


if __name__=='__main__':
    main()
