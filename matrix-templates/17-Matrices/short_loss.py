"""An exact counterexample to lossless flattening on every short piece."""
from fractions import Fraction as F
from bridge import repair,verify_path
from patches import verify
from collections import Counter

def main():
    for h in map(F,[1,7,111]):
        x=(F(0),F(0),h,h)
        y=tuple(z+h for z in x)
        old=[(F(0),x),(2*h,y)]
        new=repair(x,y,2,2*h)
        assert new==[old[0],(h,(h,)*4),old[1]]
        a=verify_path(old,2,joins=False)
        b=verify_path(new,2,joins=False)
        assert (a,b)==(6*h,4*h)
        c=Counter()
        verify(old,2,h,1,c)
        assert c["sacrificed_paths"]==1
        print("height",h,"length",2*h,"old",a,"new",b,"coarse",8*h)

if __name__=="__main__":
    main()
