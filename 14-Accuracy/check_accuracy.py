"""Exact controls for Accuracy.tex. Run with Python 3.11+."""
from fractions import Fraction as F
from random import Random

def tent_dp(h,w):
    # Unit time, integer gaps. Keep the last moving sign as part of the state.
    # A rest is legal only on the diagonal. After a decrease we may
    # restart an increase only on the diagonal. Score = time at rest.
    layer={(0,0):0}
    for t in range(1,2*h+1):
        gap=min(t,2*h-t)
        out={}
        for (u,s),score in layer.items():
            for z in ((1,0) if not u else ((-1,) if s<0 else (1,-1))):
                v=u+z
                if abs(v-gap)>w: continue
                out[v,z]=max(out.get((v,z),-1),score+(not z))
        layer=out
    return max(v for (u,s),v in layer.items() if not u)

def tents():
    n=0
    for h in range(1,61):
        for w in range(h+3):
            assert tent_dp(h,w)==2*min(w,h),(h,w)
            n+=1
    print(n,"integer tent optimizations with equal endpoints passed.")

def curve(count=1200):
    # None denotes infinity. Recover the distribution independently
    # by finite differences between successive positive marks.
    rng=Random(1701)
    n=0
    for _ in range(count):
        marks=sorted(rng.sample(range(1,101),rng.randint(1,10)))
        weights=[rng.randint(0,100) for _ in range(len(marks)+2)]
        if sum(weights)==0: weights[0]=1
        law=dict(zip([0,*marks,None],[F(v,sum(weights)) for v in weights]))
        def kernel(c,r):
            if r is None: return 0
            return 1 if r<=c else c/r
        def J(c):
            return sum(w*kernel(c,r) for r,w in law.items())
        prev=F(10**6)
        for c in sorted({F(1,4),*map(F,marks),*[F(r)-F(1,2) for r in marks]}):
            v=J(c)
            slope=4*(J(c+F(1,4))-v)
            assert 0<=slope<=prev
            prev=slope
            assert v-c*slope==sum(w for r,w in law.items() if r is not None and r<=c)
            n+=1
        assert J(F(102))==1-law[None]
    print(count,"finite laws,",n,"right-derivative inversion and concavity checks passed.")

def split():
    vals=[]
    for row in ((1,1,2),(3,1,0)):
        vals.extend((F(1,2)+F(sum(row[:i]),2*sum(row)) for i in [1,2]))
    assert vals==[F(5,8),F(3,4),F(7,8),F(1)]
    print("Hausdorff o, O and packing o, O:",*[str(v) for v in vals])

if __name__=="__main__":
    tents()
    curve()
    split()
