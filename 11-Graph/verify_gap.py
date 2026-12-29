"""Independent check of the four-dimensional exclusion via sparse matrices.
No import from the main graph code. Exact integer inequalities, Scipy SCC.
"""
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

H=132
V=[25**(H-i)*24**(i+1) for i in range(H+1)]
U=[(v//24)*25 for v in V]
V[-1]=0


def inside(l,u):
    # min S1 >= 1/170, min S2 >= 99/1700 and max S2 <= 101/500
    return (169*u[0] >= l[1]+l[2]+l[3] and
        1601*(u[0]+u[1]) >= 99*(l[2]+l[3]) and
        399*(l[0]+l[1]) <= 101*(u[2]+u[3]))


def enumerate_rows():
    for a in range(H+1):
        for b in range(a+1):
            for c in range(b+1):
                row=(a,b,c,0)
                low=[V[i] for i in row]
                high=[U[i] for i in row]
                if not inside(low,high): continue
                hit=(135*low[0] <= sum(high[1:]),
                     1599*(low[0]+low[1]) <= 101*sum(high[2:]),
                     401*(high[0]+high[1]) >= 99*sum(low[2:]))
                mask=sum(int(val)<<i for i,val in enumerate(hit))
                for i in range(4):
                    if row[i]==H or (i and row[i]==row[i-1]): continue
                    test=high.copy()
                    test[i]=low[i]
                    if inside(low,test): yield row+(row[i],),mask


def check():
    table={}
    flags=[]
    for row,hits in enumerate_rows():
        table[row]=len(table)
        flags.append(hits)
    m=len(table)
    print("vertices",m,flush=True)
    offsets=[0]
    indices=[]
    bottom=[]
    for row,i in table.items():
        x=row[:4]
        for j in set(x):
            if j<row[4]: continue
            minus=list(x)
            minus.remove(j)
            minus.append(j-1)
            h=min(minus)
            y=tuple(sorted((min(a-h,H) for a in minus),reverse=True))
            key=y+(j-1-h,)
            t=table.get(key)
            if t is not None:
                indices.append(t)
                if j==row[0]: bottom.append((i,t))
        offsets.append(len(indices))
    print("edges",len(indices),"bottom edges",len(bottom),flush=True)
    G=csr_matrix((np.ones(len(indices),np.int8),indices,offsets),shape=(m,m))
    n,part=connected_components(G,directed=True,connection="strong")
    acceptable=set(part[i] for i,j in bottom if part[i]==part[j])
    counts=Counter(part)
    totals=np.zeros(n,dtype=np.uint8)
    np.bitwise_or.at(totals,part,np.asarray(flags,dtype=np.uint8))
    print("components",n,"with internal bottom",len(acceptable))
    for k in sorted(acceptable):
        print("size",counts[k],"contact mask",int(totals[k]))
        assert totals[k]!=7
    assert m==550277 and len(acceptable)==1
    assert counts[next(iter(acceptable))]==11890
    print("The closed box is excluded.")


if __name__=="__main__":
    check()
