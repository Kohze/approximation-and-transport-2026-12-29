"""Capped entropy tests for draft 67. Standard library only, assertions on.
No floating point operations. log brackets below have integer endpoints
divided by 2**180. At a suspected tie, multiply out as rational powers.
"""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd,prod,comb,factorial
from collections import Counter
import json
from pathlib import Path
assert __debug__
scale = 2**180

def core(a,b):
    # 1 <= a/b <= 2. Write log(a/b) as twice atanh(t).
    assert 0 < b <= a <= 2*b
    t = F(a-b,a+b)
    subtotal = sum(2*t**j/j for j in range(1,151,2))
    epsilon = 2*t**151 / (151*(1-t*t))
    q = int(scale*subtotal)
    assert F(q,scale) <= subtotal and scale*(subtotal+epsilon) <= q+2
    return q

L2 = core(2,1)
@lru_cache(maxsize=None)
def L(x):
    # x log x is interpreted as 0 at x=0, including in all weighted sums.
    if not x:return 0
    k = x.bit_length()-1
    assert 0 <= k < 15
    return k*L2 + core(x,1<<k)

def partitions(n,k,cap):
    # one decreasing representative per orbit of the symmetric group
    if k==0:
        if n==0:yield ()
        return
    for a in range(min(n,cap),(n+k-1)//k-1,-1):
        for b in partitions(n-a,k-1,a):yield (a,)+b

@lru_cache(maxsize=None)
def orbit(A):
    return factorial(len(A))//prod(factorial(i) for i in Counter(A).values())

def inequality(p,counts,depth,shift):
    # D_min = Σ a/m log a + log(n/m) + shift/m log p.
    # shift = sum(m-2*branch_count) as we walk toward the median.
    # E_min/log p = p/(p-1)*raw/((p+1)m^2) + shift/m.
    m = sum(counts)
    n = len(counts)
    assert n == (p+1)*p**(depth-1)
    if depth==2:
        first = sum(sum(counts[j:j+p])**2 for j in range(0,n,p))
    else:
        first = sum(a*a for a in counts)
    raw = (p+1)*first - m*m
    rawp = p*raw
    if depth==2:
        rawp += (p+1)*(p*sum(a*a for a in counts) - first)
    energy = rawp + shift*m*(p-1)*(p+1)
    assert energy>=0
    # Compare D_min against K(p) E_min. Multiply by m^2(p-1)^2.
    # log(p+1)^2/(4p) is multiplied by 2*energy.
    d = m*(p-1)**2
    b = 2*energy
    total = (sum(a*L(a) for a in counts) + m*(L(n)-L(m)) + shift*L(p))*d
    total -= b*(2*L(p+1)-L(4*p))
    err = 32*((3*m+abs(shift))*d+3*b)
    if total>err:return 'strict'
    assert -err<=total
    # Exact equality check also covers p=2 with a long common path.
    g = gcd(b,d)
    b,d=b//g,d//g
    product = n**m * prod(a**a for a in counts)
    denom = m**m
    if shift>=0:product *= p**shift
    else:denom *= p**(-shift)
    assert product**d * (4*p)**b == denom**d * (p+1)**(2*b), (p,counts)
    return 'root' if energy==0 else 'midpoint'

def census(p,m):
    tab=Counter()
    for A in partitions(m,p+1,m//2):
        result=inequality(p,A,1,0)
        expected = 'root' if A[0]*(p+1)==m else (
            'midpoint' if 2*A[0]==m and A[1]==A[-1] else 'strict')
        assert result==expected,(p,A)
        tab[result]+=1
        tab['labelled']+=orbit(A)
    assert tab['labelled']==comb(m+p,p)-(p+1)*comb(m-m//2-1+p,p)
    return dict(p=p,total=m,**tab)

def law(p,m,depth):
    # Density at each original leaf viewed from a fixed vertex at depth <= 2.
    n=p*(p+1)
    return [F(m,n)*F(p)**(2*min(depth,int(i<p)+int(i==0))-depth) for i in range(n)]

def trees(p,m):
    # Every p-tuple is an orbit representative within a branch.
    # Sort branches by (total, tuple), and account for all labelled trees.
    branches=[(t,A) for t in range(m+1) for A in partitions(t,p,t)]
    def rec(k,n,j):
        if not k:
            if not n:yield ()
            return
        while j>=0 and k*branches[j][0]>=n:
            t,A=branches[j]
            if t<=n:
                for r in rec(k-1,n-t,j):yield (A,)+r
            j-=1
    def shape(counts):
        return tuple(sorted((tuple(sorted(counts[j:j+p],reverse=True)) for j in range(0,len(counts),p)),key=lambda a:(sum(a),a),reverse=True))
    roots=[law(p,m,i) for i in range(3)]
    mids=[[(x+y)/2 for x,y in zip(a,b)] for a,b in zip(roots,roots[1:])]
    hits={shape(v):'root' for v in roots}
    hits.update({shape(v):'midpoint' for v in mids})
    tab=Counter()
    for blocks in rec(p+1,m,len(branches)-1):
        shift=min(0,m-2*sum(blocks[0])) + min(0,m-2*blocks[0][0])
        counts=sum(blocks,())
        code=inequality(p,counts,2,shift)
        assert code==hits.get(blocks,'strict'),(p,m,blocks,code,shift)
        tab[code]+=1
        tab['rerooted']+=int(shift<0)
        tab['labelled']+=orbit(blocks)*prod(orbit(b) for b in blocks)
    assert tab['labelled']==comb(m+p*(p+1)-1,m)
    return dict(p=p,total=m,**tab)

if __name__=='__main__':
    data={'simplex':[],'trees':[]}
    for p,M in [(2,120),(3,72),(4,56),(5,60),(7,56),(11,44),(13,39)]:
        for m in range(2,M+1):
            data['simplex'].append(census(p,m))
        print('simplex',p,M,flush=True)
    for p,ms in [(2,[6,8,12,16,24,32,48,60]),(3,[6,12,18,24,30,36])]:
        for m in ms:
            item=trees(p,m)
            print('tree',item,flush=True)
            data['trees'].append(item)
    for k in ['simplex','trees']:
        data[k+'_totals']={key:sum(t.get(key,0) for t in data[k])
                    for key in ['root','midpoint','strict','labelled','rerooted']}
        print(k,data[k+'_totals'])
    Path('entropy-certified.json').write_bytes((json.dumps(data,indent=2)+'\n').encode())
