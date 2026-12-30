"""An exact nine-dimensional test for the missing endpoint in draft 5.

Use --full to construct ordinary periods at the listed scales. Arithmetic
in the state, switch, extremum and interval checks is rational. Floating
point is used only in the final diagnostic for the two-term asymptotic.
"""
import argparse,json
from fractions import Fraction as F
from math import ceil,log
from pathlib import Path

a,u,w,W,v,B,D,R=[F(i,100) for i in [101,102,103,133,134,138,138,137]]
C=D*a
A=2*a+2*u
J=2*(A+w)
K=2*(A+W)
V=[None,1+8*R,1+F(7,2)*D,K/(2*a+u),K/A,F(2),J/(A+2*w),J/(A+2*w+v),1+B/8]
one=F(1)
limit=F(1,2000)


def states(t,h):
    b=a*(1+t)
    L=C*(1+t)
    X,Y=A*(1+t-h),A*(1+h)
    U=(X-2*b)/2
    P=(Y-B)/2
    l=(J*(1+h)-X-Y)/2
    r=(K*(1+t-h)-X-Y)/2
    assert one<b<U<l<r<P<B<L
    return [[one]*9,[one]*8+[B],[b]*8+[B],[b,b]+[U]*6+[B],
            [b,b,U,U]+[l]*4+[B],[b,b,U,U,l,l,P,P,B],[b,b,U,U,r,r,P,P,B],
            [b,b]+[r]*4+[P,P,B],[b,b]+[P]*6+[B],[b,b]+[B]*7,
            [b,b]+[L]*7,[L/R]*2+[L]*7,[L/R]+[L]*8,[L]*9]


def slack(row,i):
    return V[i]*sum(row[:i])-sum(row)


def table(t,h):
    rows=states(t,h)
    zeros=[]
    for j,row in enumerate(rows):
        assert sorted(row)==row
        if j: assert all(x<=y for x,y in zip(rows[j-1],row))
        for i in range(1,9):
            b=slack(row,i)
            assert b>=0,(j,i,b)
            if not b: zeros.append((j,i))
    expected={(1,8),(5,6),(6,4),(10,2),(12,1)}
    if not h: expected|={(5,7),(6,3)}
    if not t: expected|={(5,5),(6,5)}
    assert set(zeros)==expected
    assert slack(rows[5],7)==V[7]*B*h/2
    assert slack(rows[6],3)==V[3]*a*h
    assert slack(rows[5],5)==slack(rows[6],5)==A*(t-2*h)
    return dict(t=str(t),h=str(h),zeros=zeros)


def constants():
    assert A==2*v+B and C==F(6969,5000)
    assert V[1:]==[F(299,25),F(583,100),F(539,152),F(77,29),
                  F(2),F(509,306),F(509,373),F(469,400)]
    assert max(i*(V[i]-1)/(9-i) for i in range(1,9))==D<C
    L=F(1395,1000)
    assert C*(1+limit)<L
    assert 8*L/B-7<6*v/(A+2*w)
    assert J*3*L/A<K*4/A
    assert 5*u*L/(A+2*W)<7*D-6*L
    return [table(t,h) for t,h in [(F(),F()),(limit,F()),(limit,limit/4)]]


def increments(start,end,i,j,t):
    # i,j here are the first and last moving positions, indexed from one.
    total=end[i-1]-start[i-1]
    if i==j:
        yield total
        return
    if (i,j)==(7,8):
        s=V[7]-1
        H=slack(end,7)/s
        assert 0<H<total
        remain=total
        while remain>H:
            step=min((1-s)*remain,remain-H)
            yield step
            remain-=step
        yield H
    elif (i,j)==(5,6):
        G=A*(t-2*t*t)
        assert G>0
        for _ in range(total//G):
            yield G
        if total%G: yield total%G
    elif (i,j)==(3,4):
        r=V[3]-1
        moved=slack(start,3)
        assert 0<moved<total
        yield moved
        while moved<total:
            step=min((r-1)*moved,total-moved)
            yield step
            moved+=step
    else:
        H=min(slack(row,k)/(j-k) for row in (start,end) for k in range(i,j))/2
        assert H>0
        count=ceil(total/H)
        for _ in range(count):
            yield total/count


def period(t):
    assert 0<t<=limit
    rows=states(t,t*t)
    point=rows[0][:]
    last=1
    counts=[0]*10
    hits=[0]*9
    events=[]
    length=0
    central=0
    for step,(x,y) in enumerate(zip(rows,rows[1:]),1):
        active=[k+1 for k in range(9) if x[k]<y[k]]
        i,j=active[0],active[-1]
        assert active==list(range(i,j+1))
        assert len(set(x[i-1:j]))==len(set(y[i-1:j]))==1
        before=length
        for amount in increments(x,y,i,j,t):
            assert amount>0
            for k in range(j,i-1,-1):
                if last<k: assert point[last-1]==point[k-1]
                length+=int(last!=k)
                last=k
                counts[k]+=1
                point[k-1]+=amount
                assert sorted(point)==point
                q=sum(point)
                prefix=F()
                for b in range(1,9):
                    prefix+=point[b-1]
                    m=V[b]*prefix-q
                    assert m>=0,(step,k,b,m)
                    if m==0:hits[b]+=1
        assert point==y
        events.append(length-before)
        if (i,j)==(5,6):central=length-before
    # The first maximum occurs exactly once; the period is least.
    assert last==1 and hits[1]==1 and min(hits[1:])>=1
    assert point==[C*(1+t)]*9
    assert central==2*ceil((rows[6][4]-rows[5][4])/(A*(t-2*t*t)))
    assert length==sum(events)
    logcoeff=4*(1/log(float(V[3]-1))+1/log(float(1/(V[7]-1))))
    residual=length-float(2*(W-w)/(A*t))-logcoeff*log(float(1/t))
    return dict(t=str(t),pieces=length,central=central,pieces_by_stage=events,
                contact_counts=hits[1:],two_term_residual=round(residual,5))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--out",type=Path)
    opt=parser.parse_args()
    if not __debug__:raise SystemExit("Assertions required.")
    data=dict(corners=constants(),periods=[])
    for i in range(9 if opt.full else 2):
        out=period(F(1,2000*2**i))
        print(out,flush=True)
        data["periods"].append(out)
    if opt.out:opt.out.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
