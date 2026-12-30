"""Exact interval audit of scalar levels with a prescribed sign, T=6,7,8.

Usage: python verify_scalar.py T R
Requires NumPy and SciPy, Python 3.11+. The floating iteration proposes
vectors. Every retained edge, label and final inequality is recomputed with
integers in certify(). The numerator of the tested exponent has denominator
65536. The proof of the bounds is in scalar-certificate.md.
"""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from pathlib import Path
from math import isqrt, ceil, floor
import sys, json, time, hashlib
BITS=16
GRID=1<<BITS
S=10**14
POWER=10**11

def digits(j,H,A):
 w=[]
 for i in range(H):
  j,a=divmod(j,A);w.append(a+1)
 assert j==0
 return tuple(reversed(w))

def ends(w):
 # values at 0 and 1 of the branch obtained by prepending w
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+b*x,d,c+d*x
 assert abs(a*d-b*c)==1
 q=[(b,d),(a+b,c+d)]
 if a*d<b*c:q.reverse()
 return q

def prob(a,n,d):
 return (n+d)*d,(a*d+n)*((a+1)*d+n)

def extremal(a,low,high,upper):
 x,y=prob(a,*low);z,t=prob(a,*high)
 # derivative has sign a*a-a-1-2r-r*r, decreasing in r.
 if upper and a==2:
  l,b=low;h,d=high
  if b*b>=2*l*b+l*l and d*d<=2*h*d+h*h:
   # The maximum is 3 - 2 sqrt(2). Outward rounding gives an upper bound.
   return (3*S-isqrt(8*S*S),S)
 return (x,y) if (x*t>=y*z)==upper else (z,t)

def power(q,e,upper):
 # Square root and multiplication with directed rounding at each step.
 x,y=q;u=int(upper)
 v=(x*S+u*(y-1))//y
 prod=S
 for j in range(BITS-1,-1,-1):
  v=(isqrt(v*S-1)+1 if upper else isqrt(v*S))
  if (e>>j)&1:prod=(prod*v+u*(S-1))//S
 return prod

def window(w,T,R,upper):
 if w[R]<T-1:
  # Keeping every such transition is correct even for the lower bound.
  # The tails in an actual bounded-digit string are both <1 by a fixed gap.
  return True
 x,y=ends(w[:R][::-1])[0 if upper else 1]
 z,t=ends(w[R+1:])[0 if upper else 1]
 return x*t+z*y<=(T-w[R])*y*t-(0 if upper else 1)

def graph(T,R,upper):
 A=T-1;H=2*R;n=A**H
 assert A>=5 and 2<=R<=4 and n<=1700000
 rows=[];cols=[];probs=[]
 for i in range(n):
  w=digits(i,H,A)
  r,s=ends(w[::-1])
  for a in range(1,T):
   if window(w+(a,),T,R,upper):
    rows.append(i);cols.append((i*A+a-1)%n)
    num,den=extremal(a,r,s,upper)
    probs.append(num/den)
 src=np.array(rows);dst=np.array(cols);pr=np.array(probs)
 del rows,cols,probs
 adj=csr_matrix((np.ones(len(src)),(src,dst)),shape=(n,n))
 base=(n-1)//(A-1)
 if upper:
  alive=np.ones(n,dtype=bool)
  while True:
   nxt=adj@alive.astype(float)>0
   if np.array_equal(nxt,alive):break
   alive=nxt
 else:
  _,label=connected_components(adj,directed=True,connection='strong')
  alive=label==label[base]
 assert alive[base]
 use=alive[src]&alive[dst]
 src=src[use];dst=dst[use];pr=pr[use]
 del adj,use
 print('Graph',T,R,'upper' if upper else 'lower',n,int(alive.sum()),len(src),flush=True)
 def guess(s):
  coeff=pr**s
  v=alive.astype(float)
  for _ in range(70):
   y=np.bincount(src,weights=v[dst]*coeff,minlength=n)
   r=y.max()
   y/=r
   if np.max(abs(v-y))<1e-12:v=y;break
   v=y
  return r,v
 lo=.65;hi=1.
 for _ in range(18):
  mid=.5*(lo+hi)
  r,_=guess(mid)
  if r>=1:lo=mid
  else:hi=mid
 e=ceil(hi*GRID)+1 if upper else floor(lo*GRID)-1
 assert 0<e<GRID
 _,v=guess(e/GRID)
 proposal=np.maximum(np.rint(v*POWER).astype('int64'),alive.astype('int64'))
 return e,proposal.tolist()
def certify(T,R,e,v,upper):
 A=T-1;H=2*R;n=A**H;root=(n-1)//(A-1)
 assert len(v)==n and all(isinstance(x,int) and x>=0 for x in v) and v[root]>0
 assert digits(root,H,A)==(2,)*H
 # The terminal-state proof is independent of the sparse graph iteration.
 outside=set(i for i,a in enumerate(v) if not a)
 active=n-len(outside)
 rounds=0
 if upper:
  while outside:
   # Iterate the subset actually admitting a tail of length rounds+1.
   new=set()
   for i in outside:
    w=digits(i,H,A)
    for a in range(1,T):
     if window(w+(a,),T,R,True):
      j=(A*i+a-1)%n
      assert not v[j]
      if j in outside:new.add(i);break
   assert len(new)<len(outside)
   outside=new;rounds+=1
 else:
  reached={root};front=[root]
  assert window((2,)*(H+1),T,R,False)
  while front:
   nxt=[]
   for j in front:
    tail=digits(j,H,A)
    for a in range(1,T):
     i=(a-1)*A**(H-1)+j//A
     if v[i] and i not in reached and window((a,)+tail,T,R,False):
      reached.add(i);nxt.append(i)
   front=nxt;rounds+=1
  assert len(reached)==active
 min_gap=None; edges=0
 for i in range(n):
  if not v[i]:continue
  w=digits(i,H,A)
  r,s=ends(w[::-1])
  total=0
  for a in range(1,T):
   j=(A*i+a-1)%n
   if not v[j] or not window(w+(a,),T,R,upper):continue
   edges+=1
   total+=power(extremal(a,r,s,upper),e,upper)*v[j]
  gap=v[i]*S-total if upper else total-v[i]*S
  assert gap>0,(i,gap,e)
  min_gap=gap if min_gap is None else min(min_gap,gap)
 return {'exponent_numerator':e,'exponent_denominator':GRID,'exponent':e/GRID,
 'positive_states':active,'edges':edges,'rounds':rounds,'min_integer_gap':min_gap,
 'vector_digest':hashlib.sha256(json.dumps(v).encode('ascii')).hexdigest()}

if __name__=='__main__':
 if not __debug__:raise SystemExit("Run with assertions enabled")
 T,R=map(int,sys.argv[1:]);assert T in (6,7,8)
 result={'T':T,'radius':R}
 for upper in (False,True):
  st=time.monotonic()
  e,v=graph(T,R,upper)
  key='upper' if upper else 'lower'
  result[key]=certify(T,R,e,v,upper)
  print(key,result[key],round(time.monotonic()-st,3),flush=True)
 assert result['lower']['exponent']<result['upper']['exponent']
 Path('level-%d-%d.json'%(T,R)).write_text(json.dumps(result,indent=2))
