"""Stand-alone rational verifier of a period and its least dilation. No dependencies."""
from fractions import Fraction as F
from pathlib import Path
import json,sys

def require(ok,where):
    if not ok:raise ValueError(where)

def period(cert):
    V=tuple(map(F,cert["V"]))
    L=F(cert["L"])
    d=len(V)+1
    require(d>=2 and L>1,"data")
    x=[F(1)]*d
    peak=[F(d,i) for i in range(1,d)]
    word=[]
    for n,(index,target) in enumerate(cert["steps"],1):
        require(isinstance(index,int) and 1<=index<=d,("index",n))
        j=index-1
        new=F(target)
        require(new>x[j],("length",n))
        if word:
            prev=word[-1][0]
            require(prev>=j or x[prev]==x[j],("switch",n))
        q=sum(x)
        x[j]=new
        require(x==sorted(x),("ordering",n))
        Q=sum(x)
        if word and word[-1][0]==j:word[-1]=(j,word[-1][1]*Q/q)
        else:word.append((j,Q/q))
        s=F(0)
        for i in range(d-1):
            s+=x[i]
            peak[i]=max(peak[i],Q/s)
    require(tuple(peak)==V,("maxima",peak))
    require(x==[L]*d,"final diagonal")
    require(word[0][0]==d-1 and word[-1][0]==0,"cyclic switch")
    # In log time a period permutes derivative switches, preserving
    # every moving index and every successive ratio of their times.
    pref=[0]*len(word)
    for i in range(1,len(word)):
        k=pref[i-1]
        while k and word[i]!=word[k]:k=pref[k-1]
        if word[i]==word[k]:k+=1
        pref[i]=k
    k=len(word)-pref[-1]
    if len(word)%k:k=len(word)
    least=F(1)
    for _,r in word[:k]:least*=r
    require(least**(len(word)//k)==L,"period product")
    return L,len(word),least,k

if __name__=="__main__":
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    L,n,least,k=period(json.loads(p.read_text(encoding="utf-8")))
    print("All checks passed. Dilation",L,"pieces",n,"least dilation",least,"pieces",k)
