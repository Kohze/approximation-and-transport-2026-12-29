"""Compile the new modules against existing Mathlib artifacts without changing them."""
import argparse, os, subprocess, sys, time, hashlib, re
from pathlib import Path
root = Path(__file__).resolve().parent
cli = argparse.ArgumentParser()
cli.add_argument("--mathlib", type=Path, default=root.parent.parent.parent.parent.parent/"tmp"/"lean-upstream-reuse")
cli.add_argument("--fresh", action="store_true")
cli.add_argument("--check-only", action="store_true")
cli.add_argument("modules", nargs="*", default=["GridCount","FiniteSieve"])
cli.add_argument("--source", type=Path, default=root)
args = cli.parse_args()
root = args.source.resolve()
lib = args.mathlib.resolve()
revision = "d13f23b723b8a846827a245b89c10fc7d3f11612"
assert subprocess.check_output(["git","-C",str(lib),"rev-parse","HEAD"],text=True).strip()==revision
prefix = Path(subprocess.check_output(["lean","--print-prefix"], cwd=lib,text=True).strip())
out = root / "build"
out.mkdir(exist_ok=True)
paths = [out, lib/".lake/build/lib/lean"] + [p for p in (lib/".lake/packages").glob("*/.lake/build/lib/lean")]+[prefix/"lib/lean"]
env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,paths)), LEAN_NUM_THREADS="3")
def run(name,*cmd):
    print(name, *cmd,flush=True)
    start=time.monotonic()
    job = subprocess.run([str(prefix/"bin"/(name+(".exe" if os.name=="nt" else ""))),*cmd], cwd=root,
        env=env,encoding="utf-8",errors="replace",stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
        creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS if os.name=="nt" else 0)
    print(job.stdout,flush=True)
    if job.returncode:
        raise SystemExit(job.returncode)
    if "sorryAx" in job.stdout: raise SystemExit("unproved declaration")
    print(round(time.monotonic()-start,1),"seconds",flush=True)
    return job.stdout
print(revision,flush=True)
assert "version 4.34.1" in run("lean","--version")
for m in args.modules:
    f=root/(m+".lean")
    print(hashlib.sha256(f.read_bytes()).hexdigest(),f.name,flush=True)
    if re.search(r"\b(sorry|axiom|admit|native_decide|unsafe|sorryAx)\b",f.read_text(encoding="utf-8")):
        raise SystemExit("disallowed proof token in "+f.name)
    run("lean","-j3","-DwarningAsError=true","-o",str(out/(m+".olean")),f.name)
if not args.check_only:
    if args.fresh:
        # FiniteSieve imports GridCount, so its closure includes both modules.
        if args.modules == ["GridCount","FiniteSieve"]:
            run("leanchecker","-v","--fresh","FiniteSieve")
        else:
            for module in args.modules:
                run("leanchecker","-v","--fresh",module)
    else:
        run("leanchecker","-v",*args.modules)
    print("Kernel replay passed.",flush=True)
