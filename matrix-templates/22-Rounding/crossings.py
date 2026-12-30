"""Crossings, endpoint ties and simultaneous transfers in a binary refinement."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import lcm
from itertools import product
from rounding import binary,sigma,verify_path,slope,prefixes

def test(data,eps,c):
    d=sum(k for k,p in data)
    m=sum(p for k,p in data)
    if not 0<m<d:return
    a=[];b=[];h=F(0);prev=F(0)
    for (k,p),e in zip(data,eps):
        v=F(p,k)
        if a:
            if v==prev and not e:return
            h+=max(F(0),prev-v)+e
        a+=[h]*k
        b+=[h+v]*k
        prev=v
    a=tuple(a);b=tuple(b)
    Q=binary(a,b,F(1),c)
    price=verify_path(Q,m,joins=False)
    assert price==sigma(slope(a,b,F(1)),m)
    before=prefixes(slope(a,b,F(1)))
    mesh=lcm(*range(1,d+1),60)
    for t,x in Q:
        assert mesh%t.denominator==0
        assert all(mesh%u.denominator==0 for u in x)
    for row,(t,x),(s,y) in [(a,Q[0],Q[1]),(b,Q[-2],Q[-1])]:
        p=prefixes(slope(x,y,s-t))
        for j in range(1,d):
            if row[j]>row[j-1]:assert p[j]==before[j]
    c["examples"]+=1
    c["binary_pieces"]+=len(Q)-1
    c["mixed_blocks"]+=sum(0<p<k for k,p in data)
    c["splits"]+=int(len(set(a))<len(data))
    c["merges"]+=int(len(set(b))<len(data))

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--size",type=int,default=5)
    cli.add_argument("--trials",type=int,default=100)
    cli.add_argument("--seed",type=int,default=221222)
    args=cli.parse_args()
    c=Counter()
    r=Random(args.seed)
    assert __debug__
    for k in range(1,args.size+1):
        for l in range(1,args.size+1):
            for p,q,e in product(range(k+1),range(l+1),[F(0),F(1,60),F(1,6),F(1,2)]):
                test([(k,p),(l,q)],[0,e],c)
        print(k,dict(c),flush=True)
    for i in range(args.trials):
        data=[(k,r.randrange(k+1)) for k in [r.randrange(1,7) for _ in range(r.randrange(2,7))]]
        eps=[r.choice([F(0),F(0),F(1,60),F(2,15),F(1,30)]) for k,p in data]
        test(data,eps,c)
        if i%1000==999:print(i+1,dict(c),flush=True)
    print("All checks passed.",args)
