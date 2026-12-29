"""Check prescribed-order theorems with independent gap and tied-rise tests."""
from direct import *
from check_solver import generate, valid, slack, canonical, path, Counter, random, argparse, time

def inspect(V,rows):
    d=len(V)+1
    assert valid(V)
    assert rows[0]==(F(1),)*d and rows[-1]==(rows[-1][0],)*d
    for j,row in enumerate(rows):
        assert tuple(sorted(row))==row
        a=slack(row,V)
        assert min(a[1:])>=0
        assert [i for i,v in enumerate(a) if v==0]==([] if j in (0,d) else [d-j])
    n=0
    prev=d
    for x,y in zip(rows,rows[1:]):
        assert all(i<=j for i,j in zip(x,y))
        cur=list(x)
        for a,b,target in canonical(x,y):
            assert prev>=b or cur[prev]==cur[b]
            prev=a
            assert cur[a]==cur[b]<target
            ini=slack(cur,V)
            cur[a:b+1]=[target]*(b-a+1)
            assert cur==sorted(cur)
            fin=slack(cur,V)
            assert min(fin[1:])>=0
            assert all(ini[i]>0 and fin[i]>0 for i in range(a+1,b+1))
            n+=1
        assert tuple(cur)==y
    return n

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=2000)
    cli.add_argument("--periods",type=int,default=25)
    cli.add_argument("--seed",type=int,default=5506)
    args=cli.parse_args()
    print(vars(args),flush=True)
    V,rows=reversal()
    print("Reversed order at",rows[-1][0],"prescribed order infimum",six_bound(V),
          "ordinary moves",len(list(path(V,rows))),flush=True)
    rng=random.Random(args.seed)
    total=Counter()
    for d in range(2,7):
        c=Counter()
        for i in range(args.cases):
            V=generate(d,rng,i%2)
            L=max(data(V)[1:])
            if d==6 and L<=six_bound(V):
                L=six_bound(V)
                assert descending(V,L) is None
                L+=(L-1)*F(1,1000)
                c['ordered exclusion']+=1
            rows=descending(V,L)
            assert rows
            c["states tested"]+=len(rows)
            c["rises"]+=inspect(V,rows)
            if i<args.periods:
                c["ordinary moves"]+=sum(1 for _ in path(V,rows))
                c["periods"]+=1
            if d>2:
                extra=descending(V,L*F(11,10))
                c["extra rises"]+=inspect(V,extra)
            c["tuples"]+=1
        print("d",d,dict(c),flush=True)
        total.update(c)
    print("Passed",dict(total))
