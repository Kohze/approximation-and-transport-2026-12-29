"""Independent large-denominator check of the disjoint-arc regime of draft 63."""
from pathlib import Path
import math, json, numpy as np
from time import perf_counter
t0=perf_counter()
A=6/math.pi**2
def sieve(M):
    prime=np.ones(M+1,dtype=bool)
    prime[:2]=False
    for p in range(2,math.isqrt(M)+1):
        if prime[p]: prime[p*p::p]=False
    phi=np.arange(M+1,dtype=np.int64)
    b=np.ones(M+1)
    for p in map(int,np.flatnonzero(prime)):
        a=phi[p::p]
        a-=a//p
        d=p
        old=1.
        while d<=M:
            new=2*(1-1/d)/(1-1/p)+1/d
            b[d::d]*=new/old
            d*=p
            old=new
    b[0]=0
    return phi,b
def run(phi,b,k):
    Q=2**k
    M=math.isqrt(Q)
    h=Q**-2
    B=2*math.log(Q)
    w=phi[1:Q+1]
    a=b[1:Q+1]/np.arange(1,Q+1)
    x=a/np.arange(1,Q+1)
    heights=np.zeros(Q)
    for l in range(1,M+1):
        heights[:Q//l]+=x[l-1::l]
    for q in range(1,Q//(M+1)+1):
        heights[q-1]+=x[(M+1)*q-1::q].sum()
    assert abs(np.sum(w*heights)-a.sum())/a.sum()<1.e-11
    # Independent check on representative exact divisor sums.
    for q in sorted(set([1,2,7,31,M,M+3,Q//3,Q//2,Q-1,Q])):
        expected=math.fsum(x[q-1::q])
        assert abs(heights[q-1]-expected)<2.e-11*expected
    heights*=4*A*A
    drift=4*A*A*h*a.sum()
    heights-=drift
    big=heights>=1/Q
    total=np.sum(w*np.maximum(heights,0))
    prob=1-h*w[heights>=0].sum()
    count=sum(map(int,w[heights>=0]))
    assert prob==1-count*h
    assert .5<prob<1
    assert 0 < w.sum(dtype=np.int64) <= Q*Q
    share=np.sum(w[big]*heights[big])/total
    assert 0<share<1
    approx=.25+(1+math.log(2))*math.log(B)/B
    row=dict(Q=Q,k=2*k,h=h,negative_fraction=prob,bulk=total/B**2,
             large_share=share,two_term=approx,gap=share-approx)
    print(Q,prob,share,approx,share-approx,perf_counter()-t0,flush=True)
    return row

if __name__=="__main__":
    phi,b=sieve(2**24)
    print('sieve',perf_counter()-t0,flush=True)
    out=[run(phi,b,k) for k in (6,8,10,11,12,14,16,18,20,22,24)]
    old=json.loads((Path(__file__).parent/'sweep.json').read_text())
    for row in old['sweeps'][-4:]:
        result=next(t for t in out if t['Q']==row['order'])
        for key in ['negative_fraction','large_share']:
            assert abs(result[key]-row[key])<1.e-9
    Path(__file__).with_name('large-arc.json').write_text(json.dumps(out,indent=2)+'\n')
