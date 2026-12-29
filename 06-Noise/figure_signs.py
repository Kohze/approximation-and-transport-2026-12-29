"""Plot data printed in Figure 1. This script uses the characteristic inversion
in check_probe for the finite points and the limiting series for the line."""
from check_probe import *
from pathlib import Path
if __name__=="__main__":
    lattice=centers(100)
    curve=[]
    for i in range(121):
        w=i/120
        v=rho**(2*w)
        f=prediction(v,.2,lattice)
        curve.append((w,1000*(f-.015)))
    points=[]
    for i in range(12):
        n=2*round(rho**(2*(7+(i+.5)/12))/2)
        w=math.log(n)/(2*math.log(rho))-7
        measured=finite_after(n,.2,192,9)
        fitted=prediction(n,.2,lattice)
        points.append((w,1000*(measured-.015)))
        print(n,"phase",round(w,6),"scaled squared cost",round(measured,9),
              "prediction",round(fitted,9),flush=True)
    for name,pairs in [("profile",curve),("samples",points)]:
        print(name," ".join("(%.7f,%.7f)"%u for u in pairs))
