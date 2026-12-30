"""Check coefficients, all admissible middle sizes and scores for draft 18.
The coefficients are doubled to avoid rounding in the two side programs.
We account for the overall factor two in this file.
"""
from argparse import ArgumentParser
from math import lcm,gcd
from potential import datum

def averages(m,n):
    d=m+n
    z=[(m*j)//d - ((-m*j)//d) for j in range(d+1)]
    A=[2*m-x for x in z]
    B=[x-2*j for j,x in enumerate(z)]
    for j in range(d+1):
        assert A[j]>=0 and B[j]<=0
        if j: assert A[j-1]-A[j] in (0,1,2) and B[j-1]-B[j] in (0,1,2)
    return A,B

def exact_side(d,A,L):
    # Max of twice the internal score less twice the speed correction.
    # Split off every possible rightmost block and try all its plus counts.
    opt=[[0]]
    ways=[[1]]
    seen=0
    for j in range(1,d+1):
        best=[None]*(j+1)
        count=[0]*(j+1)
        for i in range(j):
            k=j-i
            c=(j*A[j]-i*A[i])*(L//k)
            for p in range(i+1):
                old=opt[i][p]
                w=ways[i][p]
                for r in range(k+1):
                    q=p+r
                    v=old+2*L*q*(k-r)-c*r
                    if best[q] is None or v>best[q]: best[q]=v
                    count[q]+=w
                    seen+=1
        for p,v in enumerate(best):
            assert v==L*(2*p*(j-p)-p*A[j]), (d,j,p,A)
        opt.append(best)
        ways.append(count)
    return opt,ways,seen

def shape(m,n):
    d=m+n
    L=lcm(*range(1,d+1))
    A,B=averages(m,n)
    U,W,q1=exact_side(d,A,L)
    V,_,q2=exact_side(d,[-z for z in reversed(B)],L)
    num=cnt=words=0
    for a in range(1,d):
        for b in range(a,d):
            k=b-a
            l=d-b
            assert (k*m%d==0)==(k%(d//gcd(m,n))==0)
            if k*m%d: continue
            num+=1
            g,e=datum(m,n,a)
            u=m*k//d
            assert A[a]-B[b]==2*(g+k-u)
            cost=e+(k-u)*m*l
            assert cost==datum(m,n,b)[1]+u*n*a
            # Admissible stationary middle and balanced left/right counts
            f=m*a//d
            c=-((-m*a)//d)
            targets={f,c} if f!=c else {f-1,f,f+1}
            for p in targets:
                assert 0<=p<=a and 0<=m-u-p<=l
            for p in range(max(0,m-u-l),min(a,m-u)+1):
                r=m-p-u
                z=l-r
                # Reverse & exchange in the suffix, then undo the speed shift.
                parts=U[a][p]+V[l][z]-L*B[b]*l
                # Add the middle's internal pairs and all three cross terms.
                parts+=2*L*(u*(k-u)+p*(k-u+z)+u*z)
                value=d*parts+m*L*(a*A[a]+l*B[b])
                cap=2*L*(d*m*n-cost)
                assert cap-value==2*L*d*(p-f)*(p-c),(m,n,a,b,p)
                assert value<=cap
                cnt+=1
                words+=W[a][p]*W[k][u]*W[l][z]
    return q1+q2,num,cnt,words

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=12)
    args=cli.parse_args()
    assert __debug__ and args.max_d>=2
    tot=[0]*4
    for d in range(2,args.max_d+1):
        for m in range(1,d):
            tot=[x+y for x,y in zip(tot,shape(m,d-m))]
        print(d,"cumulative transitions, states, stationary splits, decorations",*tot,flush=True)
    print("Three-block score and potential checks passed.")
