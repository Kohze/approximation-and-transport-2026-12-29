"""Exact finite tests of the direct construction. Python 3.11+, standard library.

Constructs actual single-coordinate motions on a half-line segment. No
ideal simultaneous moves in the trace. All quotients and switch values
are rational. This is a finite check only.
"""
from fractions import Fraction as F
from collections import Counter
import argparse, random, json, time

def prefix(v):
    a=F(0)
    out=[a]
    for b in v:
        a+=b
        out.append(a)
    return out

def unit(v):
    u=sum(v)
    return tuple(F(a,u) for a in v)

def image(v):
    s=prefix(v)
    return tuple(F(s[j+1],s[-1]+x) for j,x in enumerate(v))

def mix(x,e,n):
    if n==1: return e
    return tuple(((n-1)*v+w)/n for v,w in zip(x,e))

def powers(r,ratio):
    assert ratio>=r
    while ratio>=r*r:
        yield r
        ratio/=r
    assert r<=ratio<r*r
    yield ratio

class System:
    def __init__(self,k,m,z,targets,x,scale,rng,counts):
        self.k,self.z,self.m=k,z,m
        self.counts=counts
        self.targets=targets
        self.x=x
        self.p=p=tuple(map(max,zip(*(image(t) for t in targets))))
        assert p[z]>0 and p[-1]>F(1,2)
        assert all(u<=v for u,v in zip(image(x),p))
        self.eta=e=min(F(1,16*k*k),p[z]/(4*k),(2*p[-1]-1)/(4*k))
        self.R=R=2/e
        self.reset=unit((F(0),)*z+(e,)*(k-z-1)+(F(1),))
        delta=min([e/2]+[sum(t[:m+1]) for t in targets])
        assert delta>0
        self.threshold=max((k+1)*R*R/e,(k+1)*R/(e*delta))
        self.W=W=self.threshold*scale
        self.V=V={k:W}
        for i in range(k-1,m,-1):
            V[i]=max(W/sum(x[:i]),V[i+1]*F(i+1-z,i-z))
            if rng.randrange(5)==0:
                V[i]*=rng.choice([3,10**5,10**15])
        self.prev=z
        self.u=(e/8,)*z
        self.initialize_reset(F(1))
        self.state=tuple(sorted(self.B+(self.extra,)))
        self.limit=F(2)
        self.round=1
        self.tolerance=F(1)
        self.active_deletions=[]

    def initialize_reset(self,c):
        e,k,z=self.eta,self.k,self.z
        self.B=self.u+(e*c,)*(k-z-1)+(c,)
        self.extra=e*c

    def point(self):
        v=self.state
        assert list(v)==sorted(v) and v[0]>0
        s=prefix(v)
        for i,val in self.V.items():
            assert s[-1]<=self.limit*val*s[i],(self.k,self.z,self.m,i,"overshoot",self.round)
        self.counts["states"]+=1

    def deletion(self,b):
        z=self.z
        assert b==tuple(sorted(b))
        v=(F(0),)*z+b[z:]
        for j,(a,u) in enumerate(zip(image(v),self.p)):
            assert a<=u,("cut",j+1,self.k,z,self.m)
        if z:
            assert b[z-1]<=self.tolerance*b[-1],("prefix not negligible",self.round)
        self.counts["deletions"]+=1

    def piece(self,pos,end):
        v=self.state
        assert v[pos]<end
        if self.prev<pos:
            assert v[pos]==v[self.prev],("up without tie",self.prev,pos)
            self.counts["upward"]+=1
        elif self.prev>pos:
            self.counts["downward"]+=1
        self.prev=pos
        self.state=v[:pos]+(end,)+v[pos+1:]
        self.point()
        self.counts["linear pieces"]+=1

    def move(self,B,old,end):
        assert tuple(sorted((*B,old)))==self.state
        assert end>=old
        if end==old: return
        self.deletion(B)
        for t in sorted({v for v in B if old<v<end}|{end}):
            pos=sum(b<=old for b in B)
            assert self.state[pos]==old
            self.piece(pos,t)
            old=t

    def step(self,f,D):
        B=self.B
        assert D[:f]==B[:f] and D[-1]>B[-1]
        assert all(D[j-1]>B[j] for j in range(f+1,self.k))
        self.move(B,self.extra,D[-1])
        for t in range(self.k-1,f,-1):
            self.move(B[:t]+D[t:],B[t],D[t-1])
        self.extra=B[f]
        self.B=D
        assert tuple(sorted((*D,self.extra)))==self.state
        self.counts["steps"]+=1

    def prepare(self,x):
        z,k,e,r=self.z,self.k,self.eta,self.R
        c=self.B[-1]
        b=min(x[-2]/e,x[-1])
        C=c*r/b
        while C*x[z]<=e*c:
            C*=r
        y=tuple(C*a for a in x)
        while c<C*b:
            h=r*c
            f=z
            while f<k-1 and y[f]<=e*c:
                f+=1
            if h==C*b and b==x[-1]:
                d=y[z:-1]
                self.counts["direct last steps"]+=1
            else:
                d=tuple(min(t,e*h) for t in y[z:-1])
            self.step(f,self.u+d+(h,))
            c=h
        while c<y[-1]:
            c=min(r*c,y[-1])
            self.step(k-1,self.B[:-1]+(c,))
            self.counts["top only"]+=1
        assert self.B==self.u+y[z:]
        return C

    def fill(self,renew=False):
        e,k,z,n=self.eta,self.k,self.z,self.round
        H=self.state[-1]
        target=e*H
        assert self.state[-2]<=target
        if renew and z:
            v=self.state[z]
            assert v>max(self.u)
            self.tolerance=max(self.tolerance,v/H)
            for j in range(z-1,-1,-1):
                self.deletion(self.state[:j]+self.state[j+1:])
                self.piece(j,v)
            self.u=(v,)*z
            self.counts["renewals"]+=1
        while self.state[z]<target:
            v=self.state
            a=v[z]
            end=min(min(b for b in v if b>a),target)
            hi=max(i for i,b in enumerate(v) if b==a)
            # At least two increments to exercise ties, even for small n.
            segments=max(2,((end-a)*n*k)//H+1)
            for l in range(1,segments+1):
                val=a+(end-a)*l/segments
                for j in range(hi,z-1,-1):
                    self.deletion(self.state[:j]+self.state[j+1:])
                    self.piece(j,val)
            self.counts["group rises"]+=1
        self.initialize_reset(H)
        assert self.state==tuple(sorted(self.B+(self.extra,)))

    def visit(self,x,top=False,renew=False):
        e,z,n=self.eta,self.z,self.round
        y=mix(x,self.reset,n)
        C=self.prepare(y)
        H=C*(self.W-1) if top else C/e
        self.move(self.B,self.extra,H)
        if top:
            s=prefix(self.state)
            U=sum(self.u)
            assert s[-1]-U==self.W*(s[-2]-U)
            self.counts["top peaks"]+=1
        if renew:
            assert self.state[self.m-1]/H<=e*e/n+sum(self.u)/H
        self.fill(renew)

    def peak(self,i):
        k,e,z=self.k,self.eta,self.z
        c=self.B[-1]
        ratio=(self.V[i]-1)*(i-z)*e/(1+(k-i)*e)
        factors=list(powers(self.R,ratio))
        for t,r in enumerate(factors):
            f=i if t+1<len(factors) else i-1
            h=self.B[-1]*r
            self.step(f,self.B[:f]+(e*h,)*(k-f-1)+(h,))
        s=prefix(self.state)
        U=sum(self.u)
        assert s[-1]-U==self.V[i]*(s[i]-U)
        self.counts["inner peaks"]+=1
        self.fill()

    def run(self,rounds):
        for n in rounds:
            assert n>=2
            self.round=n
            self.limit=F(n+1,n-1)
            self.tolerance=max(self.u,default=F(0))/self.B[-1]
            self.point()
            start=self.state[0]
            for w in self.targets:
                self.visit(w)
                self.counts["witness visits"]+=1
            self.visit(self.x,top=True)
            for i in range(self.m+1,self.k):
                self.peak(i)
            if self.m:
                e=self.eta
                a=unit((F(0),)*self.m+(e,)*(self.k-self.m-1)+(F(1),))
                self.visit(a,renew=True)
            assert self.state[0]>start
            self.counts["rounds"]+=1
        self.counts["systems"]+=1

def instance(j,rng,counts):
    k=2+j%7
    z=rng.randrange(k-1)
    m=rng.randrange(z+1,k) if z or rng.randrange(2) else 0
    def make(l):
        x=[F(0)]*l+[F(1)]
        for _ in range(l+1,k):
            x.append(x[-1]*rng.choice([1,1,1,2,3,7,10**4,10**11]))
        return unit(x)
    w=make(z)
    y=make(m)
    auxiliary=unit([0]*z+list(range(1,k-z+1)))
    x=rng.choice([w,y,auxiliary])
    targets=[w,y,auxiliary]
    counts['positive z' if z else 'zero z']+=1
    counts['no infinity' if m==0 else 'at least one infinity']+=1
    return System(k,m,z,targets,x,rng.choice([1,1,1,3,10**5]),rng,counts)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=200)
    cli.add_argument("--seed",type=int,default=31947)
    cli.add_argument("--rounds",type=int,nargs="+",default=[2,5,11])
    args=cli.parse_args()
    rng=random.Random(args.seed)
    counts=Counter()
    start=time.monotonic()
    print(vars(args),flush=True)
    for j in range(args.cases):
        try:
            instance(j,rng,counts).run(args.rounds)
        except Exception:
            print("Failed at zero-based case",j,flush=True)
            raise
        if j%50==49:
            print(j+1,"systems",counts['states'],"states",round(time.monotonic()-start,1),"seconds",flush=True)
    print("Finite checks passed.",json.dumps(counts,sort_keys=True),flush=True)
