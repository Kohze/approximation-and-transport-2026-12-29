"""Verify source digests and recorded outcomes. This does not execute Lean."""
from pathlib import Path
import sys, hashlib, argparse, re
root=Path(__file__).resolve().parent
cli=argparse.ArgumentParser()
cli.add_argument("--workspace", type=Path, help="also check external release source digests")
args=cli.parse_args()
rev="d13f23b723b8a846827a245b89c10fc7d3f11612"
pin="version 4.34.1"
lean=root/"01-Mixed"/"lean"
jobs=[(lean/"replay.log",lean,["GridCount","FiniteSieve"],["FiniteSieve"])]
for item,name in zip(["Products","Critical","Covering","SharpUpper"],["products","critical","covering","sharp"]):
    jobs.append((lean/(name+"-replay.log"),lean,[item],[item]))
u=root/"03-Uniform"/"lean"
jobs.append((u/"Peak-replay.log",u,["Peak"],["Peak"]))
jobs.append((u/"Three-replay.log",u,["Three"],["Three"]))
d=root/"05-Dilations"/"lean"
jobs.append((d/"Endpoint-replay.log",d,["Endpoint"],["Endpoint"]))
jobs.append((d/"Deletion-replay.log",d,["Deletion"],["Deletion"]))
p=root/"09-Counts"/"lean"
jobs.append((p/"Return-replay.log",p,["Return"],["Return"]))
p=root/"09-Counts"/"lean"
jobs.append((p/"Cones-replay.log",p,["Cones"],["Cones"]))
p=root/"10-Limits"/"lean"
jobs.append((p/"Labels-replay.log",p,["Labels"],["Labels"]))
p=root/"11-Graph"/"lean"
jobs.append((p/"Levels-replay.log",p,["Levels"],["Levels"]))
p=root/"12-Dimension"/"lean"
jobs.append((p/"Overlap-replay.log",p,["Overlap"],["Overlap"]))
p=root/"12-Dimension"/"lean"
jobs.append((p/"Budget-replay.log",p,["Budget"],["Budget"]))
p=root/"01-Mixed"/"lean"
jobs.append((p/"Regular-replay.log",p,["Regular"],["Regular"]))
p=root/"02-Fourier"/"lean"
jobs.append((p/"Progression-replay.log",p,["Progression"],["Progression"]))
p=root/"14-Accuracy"/"lean"
jobs.append((p/"Clip-replay.log",p,["Clip"],["Clip"]))
for tag,folder,expected,finals in [
    ("bhv","bhv_direct",12,["BHV"]),
    ("uniform","uniform_spectrum_release",2,["LocalCut","Reinsert"])]:
    path=root/"checks"/("original-"+tag+"-replay.log")
    base=args.workspace/folder/"lean" if args.workspace else None
    jobs.append((path,base,expected,finals))

def require(cond,why):
    if not cond: raise SystemExit("Failed: "+str(why))

count=0
for path,src,expected,finals in jobs:
    raw=path.read_bytes()
    log=raw.decode("utf-16" if raw.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig")
    require(pin in log and rev in log,path)
    require("Kernel replay passed." in log and "sorryAx" not in log,path)
    for m in finals:
        require("replaying "+m+" with --fresh" in log,path)
    hits=re.findall(r"^([0-9a-f]{64})\s+(\w+)\.lean\s*$",log,re.M)
    names=[m for _,m in hits]
    if isinstance(expected,int):
        require(len(set(names))==expected,path)
    else:
        require(names==expected,path)
        for group in re.findall(r"depends on axioms: \[([^\]]*)\]",log):
            require(set(group.split(", "))<=dict.fromkeys(["propext","Classical.choice","Quot.sound"]).keys(),group)
    if src is None:
        print(path.name,"replay transcript checked, external sources skipped")
        continue
    for digest,m in hits:
        file=src/(m+".lean")
        require(hashlib.sha256(file.read_bytes()).hexdigest()==digest,file)
        count+=1
    print(path.name,len(hits),"source digests and recorded outcome checked")
print(count,"source files matched.",len(jobs),"transcripts checked. No Lean process launched.")
