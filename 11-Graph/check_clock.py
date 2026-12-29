"""Random walks, exact legal lifts and direct comparisons of time averages."""
from spectrum import *
from random import Random
from math import log,exp,fsum
import argparse


def cycle(d,H,rng,n):
    start=((0,)*d,0)
    state=start
    seq=[]
    for _ in range(n):
        b,v=rng.choice(list(successors(state,H)))
        seq.append((state,b))
        state=v
    while state[0][0]:
        # Follow a minimum through all ties to reach the diagonal.
        j=state[0][0]
        seq.append((state,j))
        state=step(state[0],j,H)
    assert state==start
    return seq


def compare(d,H,b,path):
    hist,m=lift(path,H)
    s=log(b)
    length=m*s
    assert len(hist)<=d*len(path)
    # Exact integrals in log time of the true normalized coordinates.
    actual=[0.0]*d
    total=0.
    for y,i,z in hist:
        assert y==tuple(sorted(y)) and z==tuple(sorted(z))
        w=[exp(s*(j-y[-1])) for j in y]
        a=sum(w)
        c=a+w[i]*(exp(s*(z[i]-y[i]))-1)
        inc=log(c/a)
        total+=inc
        for k,r in enumerate(w):
            actual[k]+=r*(1/a-1/c) if k!=i else inc-(a-r)*(1/a-1/c)
    assert abs(total-length)<1e-8
    nominal=[0.0]*d
    rational=[0.0]*d
    advances=0
    dur=tot=0.
    change=0.
    for t,((x,g),j) in enumerate(path):
        w=[exp(-s*i) for i in x]
        z=sum(w)
        y,u=step(x,j,H)
        assert j>=g and (y,u)==path[(t+1)%len(path)][0]
        c=sum(exp(-s*i) for i in y)
        advances+=int(j==0)
        q=(b if j==0 else 1)*c/z
        dt=log(q)
        assert 0<dt<s+1e-12
        for k,r in enumerate(w):
            nominal[k]+=dt*r/z
            rational[k]+=(q-1)*r/z
        tot+=q-1
        dur+=dt
        change=max(change,abs(dur-advances*s-log(c/d)))
    assert m==advances and change<1e-8 and abs(dur-length)<1e-8
    err=fsum(abs(a-h) for a,h in zip(actual,nominal))/(2*length)
    proxy=fsum(abs(a/length-h/tot) for a,h in zip(actual,rational))/2
    eta=s+(d-1)*b**(-H)
    assert err<=3*eta+s+1e-8 and proxy<=3*eta+s+b-1+1e-8
    return len(hist),change,err/(3*eta+s),proxy/(3*eta+s+b-1),sum(j==H for _,j in path)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--trials",type=int,default=3000)
    args=parser.parse_args()
    rng=Random(29512)
    edges=pieces=resets=0
    worst=[0.,0.,0.]
    for _ in range(args.trials):
        d=rng.randint(2,9)
        H=rng.choice([1,2,3,7,15,32,55])
        b=1+1/rng.choice([1,2,4,8,12])
        path=cycle(d,H,rng,rng.randint(4,180))
        n,c,e,p,t=compare(d,H,b,path)
        edges+=len(path)
        pieces+=n
        resets+=t
        worst=list(map(max,worst,[c,e,p]))
    print("trials",args.trials,"edges",edges,"lifted pieces",pieces,"bottom class departures",resets)
    print("max cumulative clock residual",worst[0])
    print("max observed / allowed mean error",worst[1],"rational proxy",worst[2])

if __name__=="__main__":
    main()
