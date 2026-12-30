"""Direct tests of the pair schedule with simultaneous activation.

Independent of the old two-level rotation. The verifier checks the prefix
rule at every strict cut, including all joins. Use --all-rows to enumerate
all nonempty multiplicities on the initial levels.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"17-Matrices"))
from bridge import verify_path,advance,mirror

def run(d,m,y,c):
    l=d//2
    assert len(y)==l and set(y)==set(range(m)) and y==sorted(y)
    def row(j):
        return tuple(sorted([F(20*(y[(i+j)%l]+m*((i+j)//l))) for i in range(l) for _ in range(2)]
                          +([F(20*m)] if d%2 else [])))
    path=[(F(0),row(0))]
    for j in range(l+int(d%2)):
        t,x=path[-1]
        assert x==row(j)
        paired=(j<l)
        base=x[0]
        group=2 if paired else 1
        moves=[]
        for i in range(m):
            stop=len(x)-x[::-1].index(base+20*i)
            moves+=list(range(stop-group,stop))
        assert len(set(moves))==len(moves)==group*m
        if not paired:
            assert all(i%2==0 for i in moves)
        end=tuple(v+20*int(i in moves) for i,v in enumerate(x))
        if paired:
            for a,h in [(4,0),(5,1),(6,0),(8,2),(10,0),(36,0)]:
                w=list(x)
                for k,i in enumerate(moves):
                    w[i]+=F(a+(-1 if k%2==0 else 1)*h,2)
                for i in range(1,d):
                    if i in moves or i-1 in moves:
                        if i in moves and moves.index(i)%2:
                            assert w[i]-w[i-1]==h
                        else:
                            assert w[i]-w[i-1]>=2
                path.append((t+a,tuple(w)))
        path.append((t+20*group,end))
    assert path[-1]==(F(d*20),tuple(v+20*m for v in row(0)))
    cycle=list(path)
    path+= [(d*20+t,tuple(v+20*m for v in x)) for t,x in cycle[1:]]
    left=[(-u,mirror(x)) for u,x in reversed(advance(mirror(row(0)),m))]
    right=[(path[-1][0]+u,x) for u,x in advance(path[-1][1],m)]
    whole=left[:-1]+path+right[1:]
    assert all(len(set(e[1]))==1 for e in [whole[0],whole[-1]])
    val=verify_path(whole,m,joins=False)
    dual=[(t,tuple(t-z for z in reversed(x))) for t,x in whole]
    assert verify_path(dual,d-m,joins=False)==val
    c["rows"]+=1
    c["pieces"]+=2*(len(whole)-1)
    c["odd"]+=int(d%2==1)

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=10)
    cli.add_argument("--all-rows",type=int,default=8)
    a=cli.parse_args()
    assert __debug__
    c=Counter()
    for d in range(2,a.max_d+1):
        l=d//2
        if d<=a.all_rows:
            for m in range(1,l+1):
                for cuts in combinations(range(1,l),m-1):
                    run(d,m,[sum(t<=i for t in cuts) for i in range(l)],c)
        else:
            for m in range(1,l+1):
                run(d,m,[i*m//l for i in range(l)],c)
        print(d,dict(c),flush=True)
    print("All checks passed.",a)
