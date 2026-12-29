"""Exact finite tests for Finite-Tail. Zero initial entries model limits.

No use of simulation to assert the infinite concatenation or correspondence.
We check each break in a sweep, the fixed-list constraints and every
finite prefix bound. A simultaneous rise is checked as an ideal segment.
"""
from fractions import Fraction as F
from collections import Counter
import argparse,random

def unit(v):
    total=sum(v)
    return tuple(F(x,total) for x in v)

def image(v):
    s=t=0
    out=[]
    t=sum(v)
    for x in v:
        s+=x
        out.append(F(s,t+x))
    return tuple(out)

def cut(k,z,i,v):
    # i counts smallest coordinates, z zeros in these limiting states.
    return F(sum(v),sum(v[:i]))

def factors(t,r):
    assert t>=r
    while t>r*r:
        yield r
        t/=r
    assert r<=t<=r*r
    yield t

class Trace:
    def __init__(self,x,z,m,rng,count):
        self.x=x
        self.k=k=len(x)
        self.z=z
        self.m=m
        self.count=count
        # A positive-after-z witness supplies a buffer for p_{z+1} and p_k.
        y=unit([0]*z+list(range(1,k-z+1)))
        self.p=p=tuple(map(max,zip(image(x),image(y))))
        assert p[-1]>F(1,2) and p[z]>0
        self.e=e=min(F(1,20*k),p[z]/(8*k),(2*p[-1]-1)/(8*k))
        self.r=r=F(int(max(4/e,2*k*k/p[z]))+3)
        self.lam=l=e/(8*r*r)
        self.a=max(r*r,r*l**(-k)/e)
        self.base=W=10*(k+1)*self.a**2/e
        # The reciprocal caps can meet an adjacent bound exactly.
        V={k:W}
        for i in range(k-1,m,-1):
            V[i]=max(W/sum(x[:i]),V[i+1]*F(i+1-z,i-z))
            if rng.randrange(3)==0:
                V[i]*=rng.choice([3,10**18,10**60])
        self.V=V
        self.B=(F(0),)*z+(e,)*(k-z-1)+(F(1),)
        self.extra=e
        self.state=tuple(sorted((*self.B,self.extra)))
        self.ends={i:F(0) for i in V}
        self.prev=z
        self.check(self.state)

    def check(self,v):
        self.count["states"]+=1
        assert tuple(sorted(v))==tuple(v)
        assert v[self.z]>0
        q=sum(v)
        pref=F(0)
        for i,a in enumerate(v,1):
            pref+=a
            if i in self.V:
                assert q<=self.V[i]*pref,("overshoot",i,self.k,self.z)
                self.ends[i]=max(self.ends[i],q/pref)

    def delete(self,B):
        self.count["deletions"]+=1
        assert tuple(sorted(B))==tuple(B)
        for i,(u,v) in enumerate(zip(image(B),self.p)):
            assert u<=v,("bad deletion",i,self.k,B,self.p)

    def switch(self,new):
        if self.prev<new:
            assert self.state[self.prev]==self.state[new],("up without tie",self.prev,new)
        self.prev=new
        self.count["joins"]+=1

    def move(self,B,old,end):
        assert tuple(sorted((*B,old)))==self.state
        assert end>=old
        if end==old: return
        self.delete(B)
        for t in sorted({v for v in B if old<v<end}|{end}):
            pos=sum(b<=old for b in B)
            self.switch(pos)
            v=list(self.state)
            assert v[pos]==old
            v[pos]=t
            self.state=tuple(v)
            self.check(self.state)
            self.count["pieces"]+=1
            old=t

    def step(self,f,new):
        B=self.B
        D=B[:f]+tuple(new)
        assert D[f]>max(self.state)
        self.move(B,self.extra,D[-1])
        for t in range(self.k-1,f,-1):
            self.move(B[:t]+D[t:],B[t],D[t-1])
        self.extra=B[f]
        self.B=D
        assert tuple(sorted((*D,self.extra)))==self.state
        self.count["steps"]+=1

    def standard(self,f,H):
        self.step(f,[self.e*H]*(self.k-f-1)+[H])

    def prepare(self):
        x,z,k,e,r=self.x,self.z,self.k,self.e,self.r
        C=r*r/x[z]
        f=z
        for h in range(z+1,k+1):
            if h!=k and x[h-1]>=self.lam*x[h]:
                continue
            self.count["blocks"]+=1
            t=C*x[f]/r/self.B[-1]
            for a in factors(t,r):
                self.standard(f,self.B[-1]*a)
            new=[C*x[j] for j in range(f,h)]
            if h<k:
                new+=[C*x[h-1]]*(k-h-1)+[C*x[h-1]/e]
            self.step(f,new)
            f=h
        assert unit(self.B)==x
        self.move(self.B,self.extra,(self.base-1)*C)
        assert cut(k,z,k,self.state)==self.base
        self.fill()

    def fill(self):
        H=self.state[-1]
        target=self.e*H
        assert self.state[-2]<=target
        while self.state[self.z]<target:
            v=self.state
            a=v[self.z]
            end=min(b for b in v if b>a)
            end=min(end,target)
            hi=max(i for i,b in enumerate(v) if b==a)
            self.switch(hi)
            # All partial sums are affine on this segment. Test each endpoint.
            self.state=v[:self.z]+(end,)*(hi+1-self.z)+v[hi+1:]
            self.check(self.state)
            self.delete(self.state[:hi]+self.state[hi+1:])
            self.prev=self.z
            self.count["balanced"]+=1
        self.B=self.state[:self.z]+self.state[self.z+1:]
        self.extra=self.state[self.z]
        assert self.B==(F(0),)*self.z+(target,)*(self.k-self.z-1)+(H,)

    def other(self,i):
        k,z,e=self.k,self.z,self.e
        H=self.B[-1]
        ratio=(self.V[i]-1)*(i-z)*e/(1+(k-i)*e)
        s=list(factors(ratio,self.r))
        for a in s[:-1]:
            self.standard(i,self.B[-1]*a)
        self.standard(i-1,H*ratio)
        assert cut(k,z,i,self.state)==self.V[i]
        self.fill()

    def test(self):
        self.prepare()
        for i in range(self.m+1,self.k):
            self.other(i)
        assert self.ends==self.V
        self.count["traces"]+=1

def main(cases):
    rng=random.Random(31003)
    count=Counter()
    for j in range(cases):
        k=2+j%7
        z=rng.randrange(k-1)
        m=rng.randrange(z+1,k) if z or rng.randrange(2) else 0
        v=[F(0)]*z+[F(1)]
        for i in range(z+1,k):
            # Include ties, narrow gaps, many frozen groups and isolated tiny entries.
            g=rng.choice([1,1,2,3,7,10**22,10**40]) if j%5 else 1
            v.append(v[-1]*g)
        tr=Trace(unit(v),z,m,rng,count)
        tr.test()
        count["positive z" if z else "zero z"]+=1
        if j%100==99:
            print(dict(count),flush=True)
    print("All ideal traces passed.",dict(count),flush=True)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--cases",type=int,default=200)
    main(cli.parse_args().cases)
