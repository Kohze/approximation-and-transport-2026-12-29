"""Exact controls for the open-dilation paper. Python 3.11 or later."""
from fractions import Fraction as F
from collections import Counter
import math
import argparse

V=(F(0),F(9),F(530,141),F(5,2),F(1590,953),F(33,25))
star=F(42,25)
r=V[2]-1
s=V[4]-1
def slack(x,i):
    return V[i]*sum(x[:i])-sum(x)

def vertices(e):
    a=210+e
    u=213-3*e/10
    v=317+3*e/10
    B=F(320)
    C=8*a/5
    return [(F(200),)*6,(F(200),)*5+(B,),(a,)*5+(B,),
        (a,)+(u,)*4+(B,),(a,u,u,v,v,B),(a,)+(v,)*4+(B,),
        (a,)+(B,)*5,(a,)+(C,)*5,(C,)*6]

def check_affine():
    sl=[]
    for e in [F(0),F(1,10)]:
        for j,x in enumerate(vertices(e)):
            if j==4:continue
            for i in range(1,6):
                a=slack(x,i)
                if (j,i) in [(1,5),(7,1)]: assert a==0
                else: assert a>1,(e,j,i,a)
                if a>0:sl.append(a)
    print("Minimum fixed-row positive slack",min(sl))
    assert max(i*(V[i]-1)/(6-i) for i in range(1,6))==F(8,5)
    assert 317*F(1500,1590)>625*F(17,10)-800
    assert 1600-800*F(17,10)>213*F(1700,1590)
    assert F(2)/V[2]-1/V[3]==F(210,1590)
    assert 1+1/V[3]-2/V[4]==F(320,1590)
    assert 210/125==float(star)

class Period:
    def __init__(self,e):
        self.rows=vertices(e)
        self.x=list(self.rows[0])
        self.prev=1
        self.n=0
        self.contacts=Counter()
        self.verify()
    def verify(self):
        x=self.x
        assert x==sorted(x)
        for i in range(1,6):
            a=slack(x,i)
            assert a>=0,(i,x,a)
            if a==0:self.contacts[i]+=1
    def move(self,i,y):
        assert self.x[i-1]<y
        if self.prev<i:assert self.x[self.prev-1]==self.x[i-1]
        self.prev=i
        self.x[i-1]=y
        self.verify()
        self.n+=1
    def joint(self,l,j,y):
        # Recursive bisection only where a full simultaneous increment
        # would violate a prefix inequality during its descending moves.
        x=self.x[l-1]
        assert all(t==x for t in self.x[l-1:j]) and y>x
        trial=self.x[:]
        for i in range(j,l-1,-1):
            trial[i-1]=y
            if any(slack(trial,b)<0 for b in range(1,6)):
                self.joint(l,j,(x+y)/2)
                self.joint(l,j,y)
                return
        for i in range(j,l-1,-1):self.move(i,y)
    def row(self,j):
        assert tuple(self.x)==self.rows[j]
    def run(self):
        a,u,_,v,_,B=self.rows[4]
        C=self.rows[8][0]
        self.move(6,B);self.row(1)
        self.joint(1,5,a);self.row(2)
        self.joint(2,5,u);self.row(3)
        h=slack(self.rows[4],4)/s
        g=slack(self.rows[4],2)
        assert 0<g<1 and 0<h<1
        t=u
        before=0
        while t<v-h:
            t+=min((1-s)*(v-t),v-h-t)
            self.move(5,t);self.move(4,t)
            before+=1
        self.move(5,v)
        assert slack(self.x,4)==0
        self.move(4,v);self.row(4)
        self.move(3,u+g)
        assert slack(self.x,2)==0
        self.move(2,u+g)
        t=u+g
        after=0
        while t<v:
            t+=min((r-1)*(t-u),v-t)
            self.move(3,t);self.move(2,t)
            after+=1
        self.row(5)
        self.joint(2,5,B);self.row(6)
        self.joint(2,6,C);self.row(7)
        self.move(1,C);self.row(8)
        assert self.contacts==Counter({i:1 for i in range(1,6)})
        return self.n,before,after

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--depth",type=int,default=32)
    opts=p.parse_args()
    check_affine()
    leading=2*(1/math.log(float(r))+1/math.log(float(1/s)))
    print("Logarithmic coefficient",leading)
    total=0
    low,high=math.inf,-math.inf
    for j in range(1,opts.depth+1):
        e=F(1,10**j)
        period=Period(e)
        n,b,f=period.run()
        L=period.x[0]/200
        assert L==star+e/125
        residue=n-leading*(j*math.log(10)+math.log(125))
        low,high=min(low,residue),max(high,residue)
        total+=n
        if j<=5 or j%10==0 or j==opts.depth:
            print("j",j,"pieces",n,"reverse",b,"forward",f,"residual",round(residue,4),flush=True)
    print("Passed",opts.depth,"periods,",total,"pieces. Residual range",low,high)
