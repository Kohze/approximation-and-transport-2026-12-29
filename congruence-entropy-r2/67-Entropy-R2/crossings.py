"""Finite audit of the full minimum tests and signed cluster series.

The checks include all states, both determinant signs where distinct,
and all words of the indicated lengths over the small alphabets. The
thresholds are small rational test cases, not the asymptotic regime.
"""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import argparse, json
from shells import quotient


@lru_cache(None)
def low(w):
    a,b=F(0),F(1)
    for j in w[::-1]:
        a,b=1/(j+b),1/(j+a)
    return a


def check(pair):
    m,n=pair
    table=quotient(m)
    reps=sorted(set(table.values()))
    line={v:reps.index(t) for v,t in table.items()}
    size=len(reps)
    states=[g for g in product(range(m),repeat=4)
            if (g[0]*g[3]-g[1]*g[2])%m in {1,(-1)%m}]
    sizeG=len(states)
    def after(g,j):
        a,b,c,d=g
        return (b,(a+j*b)%m,d,(c+j*d)%m)
    def before(g,j):
        a,b,c,d=g
        return ((b-j*a)%m,a,(d-j*c)%m,c)
    def col(g):
        return line[g[1],g[3]]
    for j in range(1,6):
        assert {after(g,j) for g in states}==set(states)
        for g in states:
            assert after(before(g,j),j)==g
            assert col(before(g,j))==line[g[0],g[2]]
    # Each admissibility mask is indexed by the initial state for
    # the whole word. The state at a cut already includes its prefix.
    full=(1<<sizeG)-1
    @lru_cache(None)
    def masks(w):
        ms=[0]*size
        for i,g in enumerate(states):
            for j in w:
                g=after(g,j)
            ms[col(g)]|=1<<i
        assert all(t.bit_count()*size==sizeG for t in ms)
        assert sum(ms)==full
        return ms
    cuts=[F(41+i*7%11,10) for i in range(size)]
    count=0
    nonzero=0
    alternating=0
    one=0
    mixed=0
    for w in product(range(1,6),repeat=n):
        bysite=[masks(w[:i]) for i in range(n)]
        accept={}
        def test(i,j):
            good=full
            allowed=(1<<size)-1
            ambiguous=0
            for k in range(i,j):
                if w[k]<=2:
                    continue
                x=w[k]+low(w[i:k][::-1])+low(w[k+1:j])
                bits=0
                ct=0
                for c,t in enumerate(cuts):
                    if x>t:
                        bits|=bysite[k][c]
                        allowed&=~(1<<c)
                        ct+=1
                assert bits.bit_count()*size==ct*sizeG
                ambiguous+=int(0<ct<size)
                good&=full^bits
            if ambiguous<2:
                assert good.bit_count()*size==allowed.bit_count()*sizeG
            return good,ambiguous
        for length in range(1,n+1):
            for i in range(n-length+1):
                j=i+length
                accept[i,j],amb=test(i,j)
                if length==n:
                    one+=int(amb==1)
                    mixed+=int(amb>1)
                if length>1:
                    assert accept[i,j]&~(accept[i+1,j]&accept[i,j-1])==0
        # Coefficients computed state by state from A = 1 + C A.
        # Compare with the vanishing test from minimal forbidden factors.
        minimal={(i,j):(accept[i+1,j]&accept[i,j-1]&~accept[i,j])
                 for i in range(n) for j in range(i+2,n+1)}
        cover=full
        for k in range(1,n):
            cross=0
            for (i,j),bits in minimal.items():
                if i<k<j:
                    cross|=bits
            cover&=cross
        for r in range(sizeG):
            bit=1<<r
            c=[]
            partial=0
            for j in range(1,n+1):
                x=int(bool(accept[0,j]&bit))
                for k,v in enumerate(c,1):
                    if accept[k,j]&bit:
                        x-=v
                c.append(x)
                partial+=x
                assert -1<=x<=1 and 0<=partial<=1
            if c[-1]:
                assert cover&bit
                nonzero+=1
                alternating+=int(c[-1]<0)
        count+=sizeG
    return dict(m=m,n=n,group=sizeG,states_times_words=count,
                nonzero_coefficients=nonzero,negative_coefficients=alternating,
                single_ambiguous_site=one,multiple_ambiguous_sites=mixed)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    parser.add_argument("--workers",type=int,default=3)
    opt=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required.")
    cases=[(2,7),(3,6),(4,6),(5,5),(6,5),(8,4)] if opt.full else [(2,4),(3,4)]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        out=[]
        for entry in pool.map(check,cases):
            print(entry,flush=True)
            out.append(entry)
    if opt.out:
        opt.out.write_text(json.dumps(out,sort_keys=True,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
