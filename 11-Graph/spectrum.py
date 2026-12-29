"""Exact finite graph for joint ordinary/uniform exponent tests.

Rows are NONINCREASING deficits. A vertex consists of a row and the
last arrival deficit. An edge is labelled by a departure deficit.
Python 3.11+, no third-party packages. No floating-point decisions.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import deque


def departures(x):
    return [v for i, v in enumerate(x) if not i or x[i - 1] != v]


def step(x, b, H):
    i = x.index(b)
    if b:
        j = i + x.count(b) - 1
        return x[:j] + (b-1,) + x[j+1:], b-1
    return tuple(min(t+1, H) for t in x[:-1]) + (0,), 0


def successors(u,H):
    x,g = u
    for b in departures(x):
        if b >= g:
            yield b,step(x,b,H)


def components(adj):
    """Kosaraju, both traversals iterative, with an explicit vertex set."""
    rev = {u:[] for u in adj}
    for u,edges in adj.items():
        for _,v in edges:
            rev[v].append(u)
    done=set()
    post=[]
    for root in adj:
        if root in done: continue
        done.add(root)
        todo=[(root,iter(adj[root]))]
        while todo:
            u,itr=todo[-1]
            for _,v in itr:
                if v not in done:
                    done.add(v)
                    todo.append((v,iter(adj[v])))
                    break
            else:
                post.append(u)
                todo.pop()
    done.clear()
    for u in reversed(post):
        if u in done: continue
        done.add(u)
        group=[u]
        for v in group:
            for w in rev[v]:
                if w not in done:
                    group.append(w)
                    done.add(w)
        yield set(group)


def bridge(adj,S,start,end):
    if start==end: return []
    parent={start:None}
    todo=deque([start])
    while todo:
        u=todo.popleft()
        for b,v in adj[u]:
            if v not in S or v in parent: continue
            parent[v]=(u,b)
            if v==end:
                path=[]
                while v!=start:
                    v,b=parent[v]
                    path.append((v,b))
                return path[::-1]
            todo.append(v)
    raise ArithmeticError("not strongly connected")


def tour(adj,S,marks,first):
    u,b,v=first
    path=[(u,b)]
    for w in [*dict.fromkeys(marks),u]:
        path.extend(bridge(adj,S,v,w))
        v=w
    assert len(path) <= (len(marks)+1)*len(S)
    return path


def lift(path,H):
    """Return exact legal pieces as triples (start row, rank, end row).
    Absolute levels are integer exponents of the mesh ratio.
    """
    assert path
    j=next((k for k,(_,b) in enumerate(path) if b==H),None)
    if j is not None:
        path=path[j:]+path[:j]
    (x,guard),_=path[0]
    assert H not in x or j is not None
    y=[-v for v in x]
    history=[]
    current=-guard
    def move(i,dest):
        nonlocal current
        if y[i]==dest: return
        assert y[i] < dest and y[i] <= current
        old=tuple(y)
        y[i]=current=dest
        assert y==sorted(y)
        history.append((old,i,tuple(y)))
    for (x,g),b in path:
        top=y[-1]
        assert tuple(min(H,top-t) for t in y)==x and top-current==g
        if b==H:
            for i in reversed(range(x.count(H))):
                move(i,top-H)
        i=len(x)-1-x[::-1].index(b)
        move(i,top-b+1)
    m=y[-1]
    assert m-current==guard
    # The origin was taken just AFTER the first reset. Hence the last
    # reset, just before that same departure, belongs to this period.
    if j is not None:
        for i in reversed(range(path[0][0][0].count(H))):
            move(i,m-H)
    assert m>0 and y==[m-t for t in path[0][0][0]]
    assert y[history[0][1]]<=current
    return history,m


def share_bounds(bounds,low,high):
    """Mask of possible contacts. Return -1 for a forbidden row.
    The lower and upper inequalities, indexed by cut, are checked
    on a homogeneous box [low,high]. Endpoints are included.
    """
    A=sum(low)
    B=sum(high)
    hits=0
    for i,lo,hi,k,l in bounds:
        # Bounds may omit cuts
        a=sum(low[:i])
        b=sum(high[:i])
        c,d=A-a,B-b
        if lo:
            p,q=lo[0]
            if (q-p)*b < p*c: return -1
            p,q=lo[1]
            if (q-p)*a <= p*d: hits |= k
        if hi:
            p,q=hi[1]
            if (q-p)*a > p*d: return -1
            p,q=hi[0]
            if (q-p)*b >= p*c: hits |= l
    return hits


def parse(data):
    out={}
    for i,t in data.items():
        a,b=map(F,t if isinstance(t,tuple) else (t,t))
        assert 0<=a<=b<=1
        out[i]=(a.as_integer_ratio(),b.as_integer_ratio())
    return out


def decide(d,ratio,H,lower,upper,*,verbose=False):
    """Test prescribed minima and maxima of selected prefix sums.
    Specify exact values or closed intervals as pairs of fractions.

    Return None on a rigorous exclusion, a path for a nearby realization
    otherwise. Use lift(path,H) to recover its period and dilation exponent.
    """
    ratio=F(ratio)
    assert ratio>1 and d>=2 and H>0
    p,q=ratio.as_integer_ratio()
    lower,upper=parse(lower),parse(upper)
    specs=[]
    full=0
    for i in sorted(lower.keys()|upper.keys()):
        assert 1<=i<d
        k=(1<<len(specs)*2) if i in lower else 0
        l=(2<<len(specs)*2) if i in upper else 0
        specs.append((i,lower.get(i),upper.get(i),k,l))
        full|=k|l
    weights=[q**j*p**(H-j) for j in range(H+1)]
    lows=[a*q for a in weights]
    highs=[a*p for a in weights]
    lows[H]=0
    labels={}
    for t in combinations_with_replacement(range(H+1),d-1):
        x=t[::-1]+(0,)
        low=tuple(lows[z] for z in x)
        high=tuple(highs[z] for z in x)
        mask=share_bounds(specs,low,high)
        if mask<0: continue
        for g in departures(x):
            if g==H: continue
            # At entry the leftmost coordinate of its level equals
            # the arrival height, a sharpening of the outer test.
            j=x.index(g)
            top=high[:j]+(low[j],)+high[j+1:]
            if share_bounds(specs,low,top)>=0:
                labels[x,g]=mask
    adj={u:[(b,v) for b,v in successors(u,H) if v in labels] for u in labels}
    groups=largest=0
    for S in components(adj):
        first=None
        mask=0
        marks=[]
        for u in sorted(S):
            if labels[u]&~mask:
                marks.append(u)
            mask |= labels[u]
            if not first:
                for b,v in adj[u]:
                    if b==u[0][0] and v in S:
                        first=u,b,v
                        break
        if first:
            groups+=1
            largest=max(largest,len(S))
            if mask==full:
                path=tour(adj,S,marks,first)
                if verbose: print("retained",len(adj),"witness component",len(S))
                return path
    if verbose: print("retained",len(adj),"proper components",groups,"largest",largest)
    return None

def extrema(hist,r):
    r=F(r)
    pts=[]
    for y,_,_ in hist:
        w=[r**j for j in y]
        pts.append([sum(w[:i])/sum(w) for i in range(1,len(w))])
    return [(min(x),max(x)) for x in zip(*pts)]


def demo(m,H,values=("3","4","5")):
    r=F(m+1,m)
    for t in values:
        print("m =",m," H =",H," x =",t,flush=True)
        a=F(1,5)/F(t)
        path=decide(4,r,H,{1:a,2:F(1,5)},{2:F(1,3)},verbose=True)
        if path is None:
            print("excluded",flush=True)
            continue
        hist,n=lift(path,H)
        e=extrema(hist,r)
        print("edges",len(path),"pieces",len(hist),"power",n,
              "rounded triple",*(round(float(x),8) for x in (e[0][0],*e[1])),flush=True)


if __name__=="__main__":
    import sys
    if len(sys.argv)>2:
        demo(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3:] or ("3","4","5"))
    else:
        demo(16,54)
