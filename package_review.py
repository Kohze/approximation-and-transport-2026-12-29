"""Bundle the working papers, proofs and checks, excluding build caches."""
from pathlib import Path
import zipfile,hashlib,sys,re
root=Path(__file__).resolve().parent
tag=sys.argv[1] if len(sys.argv)>1 else "Review"
if not re.fullmatch(r"[a-zA-Z0-9_-]+",tag): raise ValueError("invalid tag")
out=root/"packages"
out.mkdir(exist_ok=True)
target=out/(tag+".zip")
files=[]
for p in sorted(root.rglob("*")):
    if not p.is_file(): continue
    rel=p.relative_to(root)
    if set(rel.parts)&{"build","packages","__pycache__",".lake",".git"}: continue
    if p.suffix.lower() not in {".pdf",".tex",".md",".py",".lean",".log",".txt",".toml",".json",".csv",".bib",".sty",".png",".svg"} and p.name!="lean-toolchain": continue
    if tag=="Sprint-3" and p.name in {"check_systems_alt.log","Endpoint-replay.log"}: continue
    if p.name in {"systems-local.log","check_systems.log"} and b"Finite checks passed." not in p.read_bytes():continue
    files.append((p,rel.as_posix()))
for p,name in files:
    if p.suffix==".tex" and len(p.relative_to(root).parts)==2 and not p.with_suffix(".pdf").exists():
        raise SystemExit("Missing PDF for "+name)
    if p.suffix==".md":
        for href in re.findall(r"\]\(([^)]+)\)",p.read_text(encoding="utf-8")):
            if "://" in href or href.startswith("#"): continue
            if (p.parent/href.split("#")[0]).resolve() not in {q.resolve() for q,n in files}:
                raise SystemExit("Broken local link in "+name+" to "+href)
def digest(b):
    return hashlib.sha256(b).hexdigest()
manifest=[]
with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_DEFLATED) as z:
    for p,name in files:
        data=p.read_bytes()
        manifest.append(digest(data)+"  "+name)
        z.writestr(name,data)
    z.writestr("CONTENTS.sha256","\n".join(manifest)+"\n")
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    for line in z.read("CONTENTS.sha256").decode().splitlines():
        h,name=line.split("  ",1)
        assert digest(z.read(name))==h
target.with_suffix(".zip.sha256").write_text(digest(target.read_bytes())+"  "+target.name+"\n",encoding="ascii")
print(target,len(files),"files verified,",target.stat().st_size,"bytes")
