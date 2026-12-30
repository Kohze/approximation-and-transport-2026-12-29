"""Finite evidence for the two-entry covering calculation."""
import argparse
from fractions import Fraction as F
import json
from random import Random


def trial(rng,n,mode):
    # Positive weights in common integer units.
    raw=sorted([rng.randint(1,20) for _ in range(n)],reverse=True)
    if mode==1:
        raw[1]=raw[0]
    if 2*raw[0]>=sum(raw):
        raw[1]=raw[0]
    H=2*sum(raw)
    B=[2*i for i in raw]
    b,c=B[:2]
    a=rng.randint(b+1,H//2) if mode!=2 else H//2
    A=H-a
    M=A+b
    N=max(A+c,a+b)
    assert M<H and M+N>H
    speeds=sorted([i+j for i in (A,a) for j in B],reverse=True)
    assert speeds[:2]==[M,N]
    D=sum(speeds)
    assert D==(n+2)*H
    # Compare upper counting bound with the exact row/column branch.
    if N==a+b:
        assert M+N-H==2*b
    if N==A+c:
        assert M+N-H==M-a+c
    r=M*N*speeds[-1]
    S=r//speeds[-1]
    R=r//N
    final_mass=-(D-H)*S
    fixed=sum(t*S-r for t in speeds[2:])
    branches=(M+N-H)*(S-R)
    upper=(D-H)*R+sum(max(0,N-t)*R for t in speeds)
    assert final_mass+fixed+branches==-upper
    assert upper==(2*n-1)*r-(H-M)*R
    # In the scaled coordinates use exact powers of two.
    # Solve the two boundary equations at the four corners.
    l=rng.randint(2,7)
    K=l+1
    old=rng.choice([-1,1])*F(1,2**(b-c))
    new=rng.choice([-1,1])*F(1,2**(b-c))
    if b==c:
        new=-old
    d=2**((b-c)*l)*old
    assert abs(d-new)>=F(2**((b-c)*l),2*2**(b-c))
    w1,w2=2**(b*l),F(1,2**(A*K))
    width=[]
    for y0 in (w1,-w1):
        for y1 in (w2,-w2):
            y=(y0-y1)/(d-new)
            x=y1-new*y
            assert x+d*y==y0 and x+new*y==y1
            X=x*2**(M*K)
            Y=y*2**((A+c)*K)
            assert abs(X+new*2**((b-c)*K)*Y)==2**(b*K)
            width.append(y)
    assert max(width)-min(width)<=8*2**(c*l+b-c)
    # Neither a perfect tie nor a large gap causes a missing branch.
    return ('column' if a+b>A+c else 'row' if a+b<A+c else 'both'),int(M==N)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=30000)
    args=parser.parse_args()
    rng=Random(87199)
    data=dict(row=0,column=0,both=0,tied_first=0)
    for k in range(args.trials):
        label,tie=trial(rng,rng.randint(3,10),k%4)
        data[label]+=1
        data['tied_first']+=tie
    print(json.dumps(data,indent=2))
