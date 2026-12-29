"""Recheck challenging rational inputs with the explicit order bounds."""
from direct import *
from check_direct import inspect,valid,path
from pathlib import Path
for j,line in enumerate(Path(__file__).with_name("long_inputs.txt").read_text().splitlines(),1):
    V=tuple(map(F,line.split()))
    assert valid(V)
    out=classification(V)
    assert out is not None
    goal,attained=out
    print("case",j,"infimum",goal,"attained",attained,flush=True)
    total=0
    for e in ([0] if attained else [])+[F(1,10**k) for k in (3,10,20,40)]:
        rows=descending(V,goal+e)
        inspect(V,rows)
        cost=sum(1 for _ in path(V,rows))
        print(" offset",e,"moves",cost,flush=True)
        total+=cost
    print("Verified",total,"moves",flush=True)
