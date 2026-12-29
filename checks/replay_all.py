"""Print commands or replay the new modules. The original releases are external."""
from pathlib import Path
import argparse,sys,subprocess
root=Path(__file__).resolve().parents[1]
jobs=[
    ("01-Mixed","GridCount FiniteSieve"),
    ("01-Mixed","Products Critical Covering SharpUpper Regular"),
    ("02-Fourier","Progression"),
    ("03-Uniform","Peak Three"),
    ("05-Dilations","Endpoint Deletion"),
    ("09-Counts","Return Cones"),
    ("10-Limits","Labels"),
    ("11-Graph","Levels"),
    ("12-Dimension","Overlap Budget"),
    ("14-Accuracy","Clip"),
]
p=argparse.ArgumentParser()
p.add_argument("--mathlib",type=Path)
p.add_argument("--run",action="store_true")
a=p.parse_args()
if a.run and not a.mathlib: p.error("Supply --mathlib with a prebuilt checkout.")
if a.run and not __debug__: p.error("Run Python without optimization flags.")
lib=str(a.mathlib.resolve()) if a.mathlib else "PATH_TO_PREBUILT_MATHLIB"
expected={(f,n) for f,group in jobs for n in group.split()}
actual={(f.parent.parent.name,f.stem) for f in root.glob("[0-9][0-9]-*/lean/*.lean")}
assert expected==actual,expected^actual
for folder,group in jobs:
    cmd=[sys.executable,"01-Mixed/lean/check.py","--source",folder+"/lean",
         "--mathlib",lib,"--fresh",*group.split()]
    print(subprocess.list2cmdline(cmd),flush=True)
    if a.run: subprocess.run(cmd,check=True,cwd=root)
print(len(expected),"Lean sources",("replayed" if a.run else "listed, no kernel run"))
