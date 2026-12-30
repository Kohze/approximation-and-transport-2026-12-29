"""Evaluate the proposed resolvent equation against independent digit bounds."""
import json
from pathlib import Path
from math import factorial
from itertools import combinations
import mpmath as mp
mp.mp.dps=72
root=Path(__file__).resolve().parent

def h(s,i):
    return (-1)**i*mp.rf(2*s,i)/factorial(i)
def residual(s,N,mode):
    Z=2*mp.zeta(2*s-1)/mp.zeta(2*s)
    B=mp.zeta(2*s+1)/mp.zeta(2*s)
    def r(i,j):
        if mode=='lost endpoint' and (i,j)==(1,1): return -s*Z/2
        if mode=='drop pole terms' and i+j==4: return 0
        if i+j==4:
            return Z*(-1)**i/(j+1)
        if i>j:
            return h(s,i)*r(j,i)/h(s,j)
        if i==0:
            return [Z,Z/2,(Z+B)/3,Z/4+B/2][j]
        if (i,j)==(1,1):
            return -s*(Z/2+1)
        assert (i,j)==(1,2)
        return -s*r(0,2)-s-2
    tail=[mp.zeta(2*s+i,N+1) for i in range(5)]
    def t(i,j):
        return (-1)**i*mp.rf(2*s+j,i)*tail[i+j]/factorial(i)
    def minor(A,I,J):
        i,k=I
        j,l=J
        return A(i,j)*A(k,l)-A(i,l)*A(k,j)
    def test(order):
        f=1
        for i in range(order):
            for j in range(order-i):
                f+=r(i,j)*(t(i,j) if mode=='transpose' else t(j,i))
        for I in combinations(range(3),2):
            for J in combinations(range(3),2):
                if mode!='omit minors' and 2+sum(I)+sum(J)<=order:
                    f+=minor(r,I,J)*minor(t,J,I)
        return f/Z*N**(order+1)
    return [test(i) for i in range(1,6)]

def read(path):
    return json.loads((root/path).read_text(encoding="utf-8"))
modes=['full','lost endpoint','omit minors','transpose','drop pole terms']
out={}
for row in read('cert154.json')[:5]+read('cert224.json')[:2]+read('cert239.json'):
    N=row['N']
    s=(mp.mpf(row['lo'])+mp.mpf(row['hi']))/(2*mp.mpf(10)**row["places"])
    scores={mode:residual(s,N,mode)[-1] for mode in modes}
    out[N]={mode:str(v) for mode,v in scores.items()}
    print(N,[mp.nstr(x,9) for x in scores.values()])
    assert abs(scores['full'])<16
    if N>=10**5:
        assert all(abs(scores[k])>100 for k in modes[1:])
(root/'negative.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
