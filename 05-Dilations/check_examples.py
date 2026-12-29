"""Cross-check exceptional examples without the analytical shortcuts."""
from dilation import *
from direct import classification,reversal
import time
def check(V,goal,included):
    print("V",*V,flush=True)
    t=time.monotonic()
    got,rows,(f,x,L)=optimum(V,120000)
    assert got==goal and (rows is not None)==included
    print("Exact result",got,"included",included,flush=True)
    if rows is not None:print("endpoint moves",len(list(path(V,rows))),flush=True)
    for h in [4,12,24]:
        target=goal+F(1,10**h)
        w=model_at(f,x,L,target,120000)
        assert w is not None
        print("offset 10^-"+str(h),"moves",len(list(path(V,w))),flush=True)
    print("passed in",round(time.monotonic()-t,1),"seconds",flush=True)
if __name__=="__main__":
    print("Z3",z.get_version_string(),flush=True)
    check(V6,F(42,25),False)
    check(reversal()[0],F(11,5),True)
    for t in (F(1,100),F(1,1000),F(-1,500)):
        V=list(V6)
        V[0]+=t
        V[1]+=t/10
        V[3]+=t/100
        assert valid(V)
        result=classification(V)
        assert result and not result[1]
        check(V,*result)
