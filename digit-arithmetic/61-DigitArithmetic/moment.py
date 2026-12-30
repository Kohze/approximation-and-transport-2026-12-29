"""An interval check of lim(R22-Z/3) using a transfer equation at s=1."""
from flint import arb, arb_mat, ctx
from pathlib import Path
import json
from digits import setup

def enclose(K):
    ctx.prec=5*K+192
    C=setup(K)
    z=[arb(2+i).zeta(arb(3)/2) for i in range(2*K-1)]
    H=arb_mat(K,K)
    for j in range(K):
        w=arb(1)
        for i in range(K):
            H[i,j]=z[i+j]*w
            w=w*(2+i+j)/(2*(i+1))
    # (I-L)h=x^2-1/3 and h(0)=zeta(3)/(3*zeta(2))
    value=arb(3).zeta()/(3*arb(2).zeta())
    D=arb_mat(K,K,[int(i==j) for i in range(K) for j in range(K)])-H*C
    g=[-arb(1)/12,-arb(1)/2,arb(1)/4]+[arb(0)]*(K-3)
    B=arb_mat(D)
    for j in range(K): B[0,j]=1
    sol=B.solve(arb_mat(K,1,[value]+g[1:]))
    c=[sol[i,0].mid() for i in range(K)]
    error0=(sum(c)-value).abs_upper()
    raw=D*arb_mat(K,1,c)
    # Bound the C^2 norm on [0,1] of the residual in x, using y=1-2x.
    # sum_{i>=K} i^2 2^-i = 2^(1-K)*(K^2+2*K+3)
    norm=sum(a.abs_upper()*3**i for i,a in enumerate(c))
    tail=8*norm*arb(2)**(1-K)*(K*K+2*K+3)*4
    eps=sum((raw[i,0]-g[i]).abs_upper()*max(1,4*i*i) for i in range(K))+tail
    # H=(1+x)(h-polynomial). Then norm H' <= 30*eps,
    # norm H'' <= (4*eps+20*30*eps)/0.3.
    m=sum(2*i*(i-1)*a for i,a in enumerate(c))
    m+=5/(9*arb(2).zeta())+value  # (R20-Z)/3 at s=1
    radius=error0+1100*eps
    scale=10**36
    r=int((m*scale).floor().unique_fmpz())
    assert m-radius>arb(r-1)/scale and m+radius<arb(r+2)/scale
    return dict(degree=K-1,places=36,lo=str(r-1),hi=str(r+2),
                bound=str(radius.abs_upper().str(8)))
if __name__=="__main__":
    data=enclose(210)
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
