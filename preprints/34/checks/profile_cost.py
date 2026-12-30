"""Integer checks for the profile extension in draft 34.

Time is measured on a grid with step lcm(speeds). A rate v encodes
v/B where B is the common denominator for the two weight lists.
All integrals below omit one common positive denominator.
Use python profile_cost.py --full with assertions enabled.
"""
import json,sys,time
from pathlib import Path
from itertools import product,groupby
from math import lcm
from collections import Counter
def table(a,b):
    B=sum(a)
    assert B==sum(b)
    speeds=sorted([x+y for x in a for y in b],reverse=True)
    strides=[]
    h=0
    for s,grp in groupby(speeds):
        n=s*len(list(grp))
        strides.append((s,h,h+n))
        h+=n
        if h>=B:break
    return B,speeds,strides

def calc(vs,speeds,R,H):
    # Direct common refinement of the speed threshold and mass grids.
    # All R/s in the range we need are integers.
    end=H*len(vs)
    ss=Counter(speeds)
    cap=0
    mesh=set(range(0,end+1,H))
    thresholds={}
    for s in sorted(ss,reverse=True):
        assert R%s==0
        if R//s>=end:break
        cap+=ss[s]*s
        thresholds[R//s]=cap
        mesh.add(R//s)
        if cap>=max(vs):break
    mesh=sorted(mesh)
    pos=net=best=cap=0
    for t,u in zip(mesh,mesh[1:]):
        if t in thresholds:cap=thresholds[t]
        gain=(vs[t//H]-cap)*(u-t)
        net+=gain
        best=max(net,best)
        pos+=max(gain,0)
    # Independent evaluation by allocating v in descending speed order.
    zcost=0
    for i,v in enumerate(vs):
        for s in speeds:
            z=min(s,v)
            zcost+=z*max(0,min(H,R//s-i*H))
            v-=z
            if v==0:break
    assert zcost==pos and best<=pos
    return pos,best

def ordered(vs,breaks):
    for lam in breaks:
        for i,v in enumerate(vs):
            if v<lam and any(y>lam for y in vs[i+1:]):return False
    return True

def run(a,b,n,full):
    B,speeds,parts=table(a,b)
    cuts=[lo for s,lo,hi in parts if lo>0]
    H=lcm(*speeds)
    rates=sorted({0,B,*cuts,*[min(B,l+1) for l in cuts],*[l-1 for l in cuts]})
    stats=Counter();sample=None
    for vs in product(rates,repeat=n):
        stats["profiles"]+=1
        good=ordered(vs,cuts)
        if good:stats["ordered"]+=1
        if good or (full and sum(vs)%11==0) or not sample:
            for R in [H*i for i in range(1,n*parts[-1][0]+1,2 if full else 5)]:
                L,best=calc(vs,speeds,R,H)
                stats["scale_checks"]+=1
                if good:assert L==best
                elif L>best:
                    stats["unrestricted_gaps"]+=1
                    if not sample:sample=dict(vs=vs,R=R,loss=L,best=best)
        if not good:continue
        # T is a minimum of the running average in this finite grid.
        # Test both sides of each interior kink separately.
        A=[0]
        for x in vs:A.append(A[-1]+x)
        for t in range(1,n):
            if any(A[u]*t<A[t]*u for u in range(1,n+1)):continue
            choices=[(s,lo,hi) for s,lo,hi in parts if lo*t<=A[t]<=hi*t]
            assert choices
            success=[]
            for s,lo,hi in choices:
                if min(vs[:t])>=lo and max(vs[t:])<=hi:
                    L,best=calc(vs,speeds,s*t*H,H)
                    expected=A[t]*H-sum(max(0,(k-s)*t*H) for k in speeds)
                    assert L==best==expected
                    success.append(s)
            assert success,(vs,t,choices)
            stats["cuts"]+=1
            if len(choices)==2:
                stats["kink"]+=1
                if len(success)==1:
                    stats["forced_faster" if success[0]==choices[0][0] else "forced_slower"]+=1
    return dict(a=a,b=b,B=B,rates=rates,H=H,n=n,counts=dict(stats),gap=sample)
def example():
    B,speeds,parts=table([4,3,3],[4,3,3])
    # H=5 breaks the lcm convention. Here 560/8 and 560/7
    # are integers and those are the only thresholds that matter.
    speeds=speeds[:2]
    L,best=calc([0]*15+[10],speeds,560,5)
    assert L==10 and best==0
    return dict(actual=L/B,prefix=best/B)
if __name__=="__main__":
    assert __debug__
    start=time.monotonic()
    full="--full" in sys.argv
    out=dict(counterexample=example(),cases=[])
    for a,b,n in [([4,3,3],[4,3,3],8),
                  ([5,4,4,4,3],[4,4,3,3,3,3],8),
                  ([3,2,2,2,2,2,2],[4,3,2,2,2,2],7),
                  ([6,5,4,4,3,3],[6,4,4,4,4,3],6),
                  ([5,2,2,1],[4,3,3],8)]:
        row=run(a,b,n if full else 4,full)
        out['cases'].append(row)
        print(a,b,row['counts'],round(time.monotonic()-start,1),flush=True)
        Path('profile-cost'+('' if full else '-small')+'.json').write_text(json.dumps(out,indent=2))
