"""Independent check of the four supplied vectors.

Uses the complete group of invertible 2x2 matrices over Z/4, rational
logarithm and exponential enclosures, second derivatives to enclose
probabilities and a global Lipschitz estimate to enclose each vector.
Only standard-library arithmetic is required. Assertions must be on.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import time,sys,json
assert __debug__
nodes=json.loads(Path('cusp-vectors.json').read_bytes())
D=10**11
n=2048
# Matrix representatives in row-major order. Test the actual second column.
classes=[(1,0),(1,1),(1,2),(1,3),(0,1),(2,1)]
def state(g):
    a,b,c,d=g
    # The inverse up to a unit is the adjugate.
    x,y=d-2*b,2*a-c
    i,= [i for i,(p,q) in enumerate(classes) if
        (x%4,y%4) in ((p,q),((-p)%4,(-q)%4))]
    return i
def group_checks():
    G=set(g for g in product(range(4),repeat=4) if (g[0]*g[3]-g[1]*g[2])%2)
    assert len(G)==96
    A={}
    for g in G:
        a,b,c,d=g
        special=(d-2*b)%4==0 and 2*d%4==0
        assert special==(state(g)==4)
        for j in range(1,257):
            h=(b,(a+j*b)%4,d,(c+j*d)%4)
            assert h in G
            k=state(g),j
            assert k not in A or A[k]==state(h)
            A[k]=state(h)
    assert len(A)==6*256
    return A
A=group_checks()

# Auxiliary strict estimates for the scalar pressure argument.
def up_pow(n,p,q,den=10**6):
    lo=0;hi=den
    while lo<hi:
        mid=(lo+hi)//2
        if mid**q*n**p>=den**q:hi=mid
        else:lo=mid+1
    return F(lo,den)
def zeta(p,q):
    return sum(up_pow(j,p,q) for j in range(1,5))+F(q,p-q)*up_pow(4,p-q,q)
assert F(62,63)**20*2>1 and F(254,255)**50*2>1
assert zeta(19,10)*up_pow(2,19,20)<F(94,100)
assert zeta(49,25)*up_pow(2,49,50)<F(9,10)
assert 48*zeta(19,5)*up_pow(62,19,10,10**10)/F(6,100)<F(1,2)
assert 480*up_pow(255,49,25,10**10)<F(1,16)
assert 2*2*2*19*2*8*10*up_pow(255,49,25,10**10)<F(1,2)

def ceil(a,b):return -(-a//b)
# Integer lower bound for 2 atanh(z), 0<=z<=1/3; scaled by D.
def series(z):
    w=z*z//D
    v=z*w//D
    return 2*(z+v//3+(v*w//D)//5)
# Tail is <= 2*(1/3)^7/(7*(1-1/9)), plus directed-rounding error.
assert 2*F(1,3)**7/(7*(1-F(1,9)))+F(100,D)<F(1,6000)
err=ceil(D,6000)
ln2=series(D//3)
def enclosure(a,e,upper):
    # x=a/D. x^(1-e/65536)=x exp((e/65536) log(1/x)).
    assert 0<a<D
    k=D.bit_length()-a.bit_length()
    if (a<<k)>D:k-=1
    aa=a<<k
    assert aa<=D<2*aa
    log=k*ln2+series((D-aa)*D//(D+aa))
    if upper:
        y=ceil((log+(k+1)*err)*e,65536)
        assert 0<=y<D//15
        # After the quadratic term the successive ratios are <=1/60.
        gain=D+y+ceil(y*y,2*D)+ceil(y*y*y,5*D*D)
        return ceil(a*gain,D)
    y=log*e//65536
    return a*(D+y+y*y//(2*D))//D

def endpoints(j,i):
    q=j*n+i
    return ((n+i)*n*D)//(q*(q+n))
def weight(j,i,e,upper):
    # p=(1-j)/(j+x)+j/(j+1+x), so |p''| <= 4/j^2.
    # An interior extremum differs from a boundary by <= 2/(j*n)^2.
    a,b=endpoints(j,i),endpoints(j,i+1)
    pad=ceil(2*D,j*j*n*n)
    return enclosure(max(a,b)+1+pad if upper else min(a,b)-pad,e,upper)

def evaluate(v,x,q):
    k,r=divmod(32*x,q)
    return v[k] if r==0 else v[k]+((v[k+1]-v[k])*r)//q
def test(e,upper,joint):
    start=time.monotonic()
    V=nodes[str(e)]
    assert len(V)==(6 if joint else 1)
    assert all(len(v)==33 and all(type(y) is int and y>0 for y in v) for v in V)
    slope=[32*max(abs(a-b) for a,b in zip(v,v[1:])) for v in V]
    mingap=None
    for i in range(n):
        weights=[0]+[weight(j,i,e,upper) for j in range(1,257)]
        for g,v in enumerate(V):
            cap=(64 if g==4 else 256)-(0 if upper else 2)
            total=0
            for j in range(1,cap+1):
                u=A[g,j] if joint else 0
                t=j*n+i
                y=evaluate(V[u],n,t)
                error=ceil(slope[u]*n,t*(t+1))
                total+=weights[j]*(y+1+error if upper else y-error)
            x=evaluate(v,i,n)
            rad=ceil(slope[g],n)
            delta=(x-rad)*D-total if upper else total-(x+1+rad)*D
            if mingap is None or delta<mingap:mingap=delta
    print(e,mingap,round(time.monotonic()-start,1),flush=True)
    return mingap

res={e:test(e,up,joint) for e,up,joint in [(176,False,False),(140,True,False),(256,False,True),(208,True,True)]}
assert all(x>0 for x in res.values())
Path("cusp-independent.json").write_text(json.dumps(dict(gaps=res,mesh=n,scale=D,states=96),indent=2))
