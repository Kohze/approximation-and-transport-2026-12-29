"""Rebuild LaTeX drafts in their own folders. Optional Poppler previews."""
from pathlib import Path
import subprocess, argparse, re, shutil

root=Path(__file__).resolve().parent
cli=argparse.ArgumentParser()
cli.add_argument("--render", action="store_true")
cli.add_argument("names",nargs="*",help="optional list of filenames without .tex")
opt=cli.parse_args()
sources=sorted(root.glob("[0-9][0-9]-*/*.tex"))
if opt.names:
    sources=[p for p in sources if p.stem in opt.names]
    if set(opt.names)!={p.stem for p in sources}: raise SystemExit("unknown manuscript")
if not sources: raise SystemExit("no paper sources found")
for p in sources:
    b=p.parent/"build"
    b.mkdir(exist_ok=True)
    for i in [1,2,3]:
        result=subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error",
            "-output-directory=build",p.name],cwd=p.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (b/f"console-{i}.txt").write_bytes(result.stdout)
        if result.returncode:
            raise SystemExit(result.stdout.decode(errors="replace")[-2000:])
        log=(b/(p.stem+".log")).read_text(errors="replace")
        if i>=2 and not re.search("Rerun to get|Label.s. may have changed",log): break
    issues=re.findall(r"^.*(?:LaTeX Warning|Overfull|undefined references|multiply defined|Rerun to get).*$",log,re.M)
    if issues: raise SystemExit(str(issues))
    pdf=b/(p.stem+".pdf")
    if not pdf.read_bytes().startswith(b"%PDF-"): raise SystemExit("invalid PDF")
    shutil.copyfile(pdf,p.with_suffix(".pdf"))
    pages=re.findall(r"\((\d+) pages?, \d+ bytes\)","".join(log.splitlines()))
    print(p.stem, pages[-1] if pages else "?", "pages",pdf.stat().st_size,"bytes",flush=True)
    if opt.render:
        preview=b/("render-"+str(pages[-1] if pages else "latest"))
        preview.mkdir(exist_ok=True)
        subprocess.run(["pdftoppm","-scale-to","820","-png",str(pdf),str(preview/"page")],check=True)
        if pages: assert len(list(preview.glob("page-*.png")))==int(pages[-1])
