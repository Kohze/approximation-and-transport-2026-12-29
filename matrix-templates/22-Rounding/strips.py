"""Rank-one rounding with simultaneous occupation control.

All arithmetic uses integer microlevels. This checker uses bipartite
matching in place of chain flows. A slot is one unit of cumulative
mass for a label. All whole slots are mandatory, the last fraction
is optional. Edges connect slots to strips with overlapping mass.
"""
from argparse import ArgumentParser
from bisect import bisect_left
from collections import defaultdict, Counter, deque
from random import Random

def makepath(d, height, rng):
    x=[0]*d
    cap=d-1
    moves=[]
    while x[0]<height:
        while cap<d-1 and x[cap+1]==x[cap]:
            cap+=1
        limit=cap
        while x[limit]==height: limit-=1
        a=rng.randrange(limit+1)
        b=a
        while b+1<d and x[b+1]==x[a]:b+=1
        assert b<=cap
        top=height if b+1==d else x[b+1]
        z=rng.randint(x[a]+1,top)
        if rng.randrange(3)==0:z=top
        moves.append((a,b,x[a],z))
        x[a:b+1]=[z]*(b-a+1)
        cap=b
    return moves

def labels(d,H,moves):
    out=[[] for _ in range(H)]
    for a,b,h,k in moves:
        for i in range(h,k):
            if out[i]:assert out[i][-1][0]==b+1
            else:assert b==d-1
            out[i].append((a,b))
    assert all(v[-1][0]==0 for v in out)
    return list(map(tuple,out))

def augment(src,adj,match):
    pred={src:None}
    todo=deque([src])
    while todo:
        curr=todo.popleft()
        for v in adj[curr]:
            if v not in match:
                while True:
                    old=match.get(curr)
                    match[curr]=v
                    match[v]=curr
                    if curr==src:return
                    curr,v=pred[curr],old
            u=match[v]
            if u not in pred:
                pred[u]=curr
                todo.append(u)
    raise AssertionError('no augmentation')

def choose(words,D,cnt):
    N=len(words)//D
    totals=Counter()
    adj=defaultdict(list)
    mandatory=[]
    first={}
    for i in range(N):
        for j in range(i*D,(i+1)*D):
            v=words[j]
            s=(v,totals[v]//D)
            if (i,s) not in first:
                adj[i].append(s)
                adj[s].append(i)
                first[i,s]=j
            totals[v]+=1
            if totals[v]%D==0:mandatory.append(s)
    match={}
    for s in mandatory:
        augment(s,adj,match)
    for i in range(N):
        if i not in match:augment(i,adj,match)
    ints=Counter()
    samples=[]
    for i in range(N):
        j=first[i,match[i]]
        samples.append(j)
        for k in range(i*D,(i+1)*D):ints[words[k]]+=1
        ints[words[j]]-=D
        assert all(abs(ints[words[k]])<D for k in range(i*D,(i+1)*D))
    assert all(s in match for s in mandatory)
    cnt['strips']+=N
    cnt['slots']+=len(mandatory)
    cnt['labels']+=len(totals)
    return samples,totals

def check(d,N,D,rng,cnt):
    path=makepath(d,N*D,rng)
    words=labels(d,N*D,path)
    samples,types=choose(words,D,cnt)
    rnd=[]
    old=[0]*d
    new=[0]*d
    delta=Counter()
    bounds=Counter(b for group in types for b in group)
    cap=d-1
    for a,b,h,k in path:
        lo=bisect_left(samples,h)
        hi=bisect_left(samples,k)
        old[a:b+1]=[k]*(b-a+1)
        assert all(new[i]==lo for i in range(a,b+1))
        if hi!=lo:
            while cap<d-1 and new[cap+1]==new[cap]:cap+=1
            assert b<=cap
            new[a:b+1]=[hi]*(b-a+1)
            assert new==sorted(new)
            rnd.append((a,b,lo,hi))
            cap=b
        delta[a,b]+=k-h-(hi-lo)*D
        assert abs(delta[a,b])<=(bounds[a,b]+1)*D
        assert abs(sum(old)-D*sum(new))<=d*D
        assert all(abs(x-y*D)<=D for x,y in zip(old,new))
    assert labels(d,N,rnd)==[words[j] for j in samples]
    cnt['original']+=len(path)
    cnt['surviving']+=len(rnd)
    cnt['cases']+=1

if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument('--trials',type=int,default=200)
    p.add_argument('--max-d',type=int,default=12)
    p.add_argument('--seed',type=int,default=221508)
    args=p.parse_args()
    rng=Random(args.seed)
    cnt=Counter()
    for d in range(2,args.max_d+1):
        for _ in range(args.trials):
            check(d,rng.randint(10,120),rng.randint(2,50),rng,cnt)
        print(d,dict(cnt),flush=True)
    print('All checks passed.',args)
