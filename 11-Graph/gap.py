from spectrum import *
import sys
def gap(m,H,eps,left,right):
    print("m",m,"H",H,"scale error",eps,"window",left,right,flush=True)
    lo={1:(F(1,17*right),F(1,17*left)),2:((1-eps)/17,(1+eps)/17)}
    hi={2:((1-eps)/5,(1+eps)/5)}
    p=decide(4,F(m+1,m),H,lo,hi,verbose=True)
    if p:
        hist,n=lift(p,H)
        print("not separated",len(hist),n,flush=True)
    else:
        print("excluded",flush=True)
    return p
if __name__=="__main__":
    for data in sys.argv[1:]:
        m,H,s,l,r=map(int,data.split(","))
        gap(m,H,F(1,s),F(l,10),F(r,10))
