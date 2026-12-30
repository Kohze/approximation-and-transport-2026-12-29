"""Integer-arithmetic stress tests of the common potential in draft 18.

The dynamic program ranges over ordered decompositions of a run of j
coordinates into blocks with arbitrary plus counts. It computes the
largest corrected score at each total count. No paths or templates are
approximated by the test. The potential values and the affine deficits
use different formulas, checked for equality at every integer cut.
"""
from argparse import ArgumentParser

def datum(m,n,j):
    d=m+n
    f,r=divmod(m*j,d)
    u=f+int(r!=0)
    gamma=m+j-f-u
    cost_num=m*n*j*(d-j)+r*(d-r)
    assert cost_num%d==0
    return gamma,cost_num//d

def coeffs(m,n):
    d=m+n
    gamma=[0]+[datum(m,n,j)[0] for j in range(1,d)]
    A=[0]*d
    for j in range(d-2,0,-1):
        A[j]=A[j+1]+max(0,gamma[j]-gamma[j+1])
    B=[0]+[A[j]-gamma[j] for j in range(1,d)]
    B[0]=B[1]
    A.append(A[-1])
    B.append(0)
    assert all(0<=A[j]-A[j+1]<=1 for j in range(1,d))
    assert all(0<=B[j]-B[j+1]<=1 for j in range(d-1))
    return A,B

def left_run(d,A):
    # Return max of score minus potential summand over partitions of
    # every prefix, along with the total number of sorted block words.
    # Work in units of L=lcm(1,...,d), so all arithmetic is integral.
    from math import lcm
    L=lcm(*range(1,d+1))
    value=[[0]]
    ways=[[1]]
    checks=0
    for j in range(1,d+1):
        best=[None]*(j+1)
        count=[0]*(j+1)
        for i in range(j):
            k=j-i
            c=(j*A[j]-i*A[i])*(L//k)
            for p in range(i+1):
                old=value[i][p]
                w=ways[i][p]
                for r in range(k+1):
                    q=p+r
                    v=old+L*q*(k-r)-c*r
                    if best[q] is None or v>best[q]: best[q]=v
                    count[q]+=w
                    checks+=1
        for p,v in enumerate(best):
            assert v==L*(p*(j-p)-p*A[j]), (d,j,p,A)
        value.append(best)
        ways.append(count)
    return L,value,ways,checks

def check_shape(m,n):
    d=m+n
    A,B=coeffs(m,n)
    # Reverse and exchange the signs for the right side.
    rev=[-y for y in B[::-1]]
    L,U,W,c1=left_run(d,A)
    _,V,_,c2=left_run(d,rev)
    constraints=patterns=0
    for j in range(d+1):
        for p in range(max(0,j-n),min(j,m)+1):
            # The right block has m-p positives, n-(j-p) negatives.
            k=d-j
            r=m-p
            z=k-r
            actual=d*(U[j][p]+V[k][z]+L*(p*z-B[j]*k))
            actual+=m*L*(j*A[j]+k*B[j])
            cap=L*(d*m*n-(datum(m,n,j)[1] if 0<j<d else 0))
            assert actual<=cap,(m,n,j,p,actual,cap)
            if p==m*j//d or p==-(-m*j//d):
                assert actual==cap
            constraints+=1
            patterns+=W[j][p]*W[k][z]
    # Nonpositivity at all extreme rays of ordered zero-sum rows,
    # for every choice of cut, including arbitrary positions through ties.
    coeff1=[(j+1)*A[j+1]-j*A[j] for j in range(d)]
    coeff2=[(d-j)*B[j]-(d-j-1)*B[j+1] for j in range(d)]
    for cut in range(d+1):
        row=coeff1[:cut]+coeff2[cut:]
        S=sum(row)
        z=0
        for h in range(1,d):
            z+=row[h-1]
            # Phi at (-(d-h),...,h) is h*S-d*z.
            assert h*S<=d*z,(m,n,cut,h,row)
    return c1+c2,constraints,patterns

if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--max-d",type=int,default=16)
    args=cli.parse_args()
    assert __debug__ and args.max_d>=2
    tot=[0]*3
    for d in range(2,args.max_d+1):
        for m in range(1,d):
            tot=[x+y for x,y in zip(tot,check_shape(m,d-m))]
        print(d,"cumulative transitions, cut constraints, decorated words",*tot,flush=True)
    print("All potential checks passed.")
