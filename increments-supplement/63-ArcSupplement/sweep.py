"""Integrate the unsmoothed finite Davenport series between all events."""
import numpy as np
from pathlib import Path
import math,json
A=6/math.pi**2

def coefficients(Q):
    # Compute a(n) once by inversion and once using prime powers.
    vals = np.zeros(Q+1)
    mult = np.ones(Q+1)
    visited = np.zeros(Q+1,dtype=bool)
    for i in range(1,Q+1):
        vals[i::i] += 1/i
    vals **= 2
    for i in range(1,Q+1):
        vals[2*i::i] -= vals[i]
        if i==1 or visited[i]: continue
        visited[i::i]=True
        p = i
        before = 1.
        while p <= Q:
            after = (2*(1-1/p)/(1-1/i)+1/p)/p
            mult[p::p] *= after/before
            p *= i
            before = after
    assert np.max(np.abs(vals[1:]-mult[1:]))<1.e-11
    return mult

def moments(Q,k):
    h = 2.**(-k)
    B = -math.log(h)
    a = coefficients(Q)
    a[0]=0
    slope = 4*A*A*a.sum()
    jumps = 4*A*A*a[1:]/np.arange(1,Q+1)
    xs,ws = [],[]
    for q in range(1,Q+1):
        num=np.arange(q)
        y=num[np.gcd(q,num)==1]/q
        xs.append(y)
        ws.append(np.full(y.size,jumps[q-1::q].sum()))
    x=np.concatenate(xs)
    w=np.concatenate(ws)
    del xs,ws
    assert abs(w.sum()-slope)<1.e-9
    start=w[(x>0)&(x<=h)].sum()-slope*h
    edges=np.concatenate(((x-h)%1,x))
    changes=np.concatenate((w,-w))
    del x
    order=np.argsort(edges)
    widths=np.diff(edges[order],prepend=0.,append=1.)
    changes[edges==0]=0
    y=start+np.concatenate(([0.],np.cumsum(changes[order])))
    del changes,edges,order
    assert abs(widths@y)<1.e-10
    m=np.maximum(y,0)@widths
    high=y>=math.sqrt(h)
    ratio=(y[high]@widths[high])/m
    avg2=(y*y)@widths/h
    if Q*Q*h<=1:
        assert abs(avg2-(w@w-slope*slope*h))<1.e-7
    pneg=widths[y<0].sum()
    bulk=m/(h*B*B)
    print(Q,k,round(pneg,5),round(bulk,6),round(ratio,5),round(avg2,5),flush=True)
    return dict(order=Q,step_power=k,negative_fraction=pneg,scaled_positive=bulk,
                large_share=ratio,scaled_square=avg2)

if __name__=="__main__":
    arr = [moments(8*2**(k//2),k) for k in (8,10,12,14,16)]
    arr += [moments(2**(k//2),k) for k in (12,16,20,22)]
    assert all(r["large_share"]>0 for r in arr)
    Path(__file__).with_name("sweep.json").write_text(json.dumps(
       dict(bulk_limit=A*A/2,large_share_limit=.25,sweeps=arr),indent=2)+"\n",
       encoding="utf-8")
