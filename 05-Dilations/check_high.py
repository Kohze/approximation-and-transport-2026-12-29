"""Finite rational checks of the open families with all exterior contacts."""
from direct import *
from dilation import slack,path,valid
import argparse

def high(d):
    k=(d-4)//2
    h=d-4-k
    delta=F(1,1000*d**3)
    B=D=1+F(1,2*k)
    a,u,v=1+delta,1+2*delta,B-2*delta
    pin=(a,)*h+(u,u,v,v)+(B,)*k
    Q=sum(pin)
    ds=(None,)+tuple(B-abs(j-h)*delta if j<=h else
          B-abs(j-h-4)*delta if j>=h+4 else
          j*(Q/sum(pin[:j])-1)/(d-j) for j in range(1,d))
    V=tuple(1+ds[j]*(d-j)/j for j in range(1,d))
    assert valid(V) and max(ds[1:])<a*D
    alpha=2/V[h]-1/V[h+1]
    beta=1+1/V[h+1]-2/V[h+2]
    endpoint=ds[h]*k*ds[h+4]*alpha/(h*beta)
    assert endpoint==D*a
    assert [i for i,t in enumerate(slack(pin,V)) if t==0]==[h+1,h+2,h+3]
    assert V[h]>2>V[h+2]
    for e in [delta/5,delta/10**6,delta/10**15]:
        A=a+e/h
        U=u-(1-1/V[h+1])*e/2
        W=v+(1-1/V[h+1])*e/2
        C=D*A
        mid=(A,)*h+(U,U,W,W)+(B,)*k
        assert sum(mid)==Q+e
        assert v*(h+2)/(h*a+2*u)>1+(h+4)*(C/B-1)
        assert u*(k+2)*C/(2*v+k*B)<(k+4)*D-(k+3)*C
        gaps=slack(mid,V)
        g=gaps[h+1]
        y=gaps[h+3]/(V[h+2]-1)
        assert 0<g<W-U and 0<y<W-U
        assert gaps[h+2]==0
        start=(F(1),)*d
        rows=[start]+[start[:i]+(ds[i],)*(d-i) for i in range(d-1,h+3,-1)]
        rows+=[(A,)*(h+4)+(B,)*k,
               (A,)*h+(U,)*4+(B,)*k,
               (A,)*h+(U,U,W-y,W)+(B,)*k,
               mid,
               (A,)*h+(U,U+g,W,W)+(B,)*k,
               (A,)*h+(W,)*4+(B,)*k,
               (A,)*h+(B,)*(k+4)]
        rows+=[(C/ds[i],)*i+(C,)*(d-i) for i in range(h,0,-1)]
        rows+=[(C,)*d]
        cuts=[i for x in rows for i,w in enumerate(slack(x,V)) if w==0]
        assert cuts==list(range(d-1,0,-1))
        yield sum(1 for _ in path(V,rows))
if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--top",type=int,default=16)
    args=cli.parse_args()
    n=0
    for d in range(6,args.top+1):
        m=list(high(d))
        print("d",d,"moves",m,flush=True)
        n+=sum(m)
    print("Passed",3*(args.top-5),"periods",n,"moves")
