"""Direct constructions in dimensions 2 through 6. Python 3.11+."""
from fractions import Fraction as F

def data(V):
    d=len(V)+1
    return (None,)+tuple(i*(v-1)/(d-i) for i,v in enumerate(V,1))

def six_bound(V):
    R,_,D,_,S=data(V)[1:]
    return R*S*(2/V[1]-1/V[2])/(1+1/V[2]-2/V[3])

def descending(V,L):
    """Argument of the low-dimensional and prescribed-order theorems.
    Input consists of admissible fractions. In dimension six None rules
    out only the order of the three contacts in Theorem chron.
    """
    d=len(V)+1
    assert 2<=d<=6
    D=data(V)
    if L<max(D[1:]):return None
    if d==6 and L<=six_bound(V):return None
    one=F(1)
    start=(one,)*d
    end=(L,)*d
    x=(one,)*(d-1)+(D[-1],)
    y=(L/D[1],)+(L,)*(d-1)
    if d==2:
        # For nonminimal L a contact-free extension would be needed.
        assert L==D[1]
        return [start,x,end]
    if d==3:return [start,x,y,end]
    B=max(D[-1],D[-2])
    C=2*D[-2]-B
    w=(one,)*(d-2)+(C,B)
    if d==4:return [start,x,w,y,end]
    f=min(L/D[1],L/D[2])
    g=2*L/D[2]-f
    z=(f,g)+(L,)*(d-2)
    if d==5:return [start,x,w,z,y,end]
    u=3-3*V[2]/V[1]
    v=3*V[2]/V[3]-3
    a,b=3-2*u,3*D[3]-2*v
    assert 1<u<D[3] and 1<v<D[3]
    if B<b:t=one
    else:
        left=B/b
        right=L/D[3]
        if a>0:right=min(right,f/a)
        if v<3:right=min(right,2/(3-v))
        assert left<right
        t=(left+right)/2
    p=max(t,(3*t-f)/2,3*t-2*L/D[2])
    r=min(D[3]*t,(3*D[3]*t-B)/2,3*D[3]*t-2*D[4])
    assert p<u*t and r>v*t and p<r
    mid=(min(f,p),min(g,p),p,r,max(r,C),max(r,B))
    return [start,x,w,mid,z,y,end]

def reversal():
    V=(F(12),F(500,133),F(5,2),F(750,449),F(131,100))
    w,t,L=F(10943,5000),F(1044027,665000),F(11,5)
    assert L==max(data(V)[1:])<six_bound(V)
    rows=[(1,)*6,(1,1,1,F(149,100),F(149,100),F(152,100)),
          (1,F(3,2),F(152,100),F(152,100),F(152,100),w),
          (1,F(3,2),t,t,t,w),(1,)+(L,)*5,(L,)*6]
    return V,[tuple(map(F,x)) for x in rows]

def classification(V):
    """Return (infimum, attained) if the explicit results suffice, else None."""
    d=len(V)+1
    ds=data(V)
    M=max(ds[1:])
    if d<=5 or all(V[i-1]>d-i+1 for i in range(2,d)):return M,True
    if d!=6:return None
    R,_,D,_,S=ds[1:]
    J=six_bound(V)
    if J<M:return M,True
    m=1-V[4]/V[3]
    K1=5*R*D/(3+2*D)
    K5=max(S*D/(5*m),min(R*S/(5*m),R*(1-4*m)*D/m))
    if J<min(K1,K5):return J,False
    return None
