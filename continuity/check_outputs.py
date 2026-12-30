"""Cross-check PDF text, pagination and LaTeX source references with Poppler."""
from pathlib import Path
import re,subprocess
root=Path(__file__).resolve().parent
def read(*cmd):
    return subprocess.check_output(cmd,cwd=root).decode('utf-8','replace')
numpages=count=0
for tex in sorted(root.glob('[0-9][0-9]-*/*.tex')):
    pdf=tex.with_suffix('.pdf')
    info=read('pdfinfo',str(pdf))
    n=int(re.search(r'^Pages:\s*(\d+)',info,re.M)[1])
    out=read('pdftotext','-layout','-enc','UTF-8',str(pdf),'-')
    pages=out.split('\f')
    if not pages[-1].strip(): pages.pop()
    assert len(pages)==n and all(len(p.strip())>60 for p in pages),pdf
    assert '??' not in out and '\ufffd' not in out,pdf
    s=tex.read_text(encoding="utf-8")
    keys=re.findall(r'\\bibitem(?:\[[^]]+\])?\{([^}]+)\}',s)
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    cites=set(k.strip() for group in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',s) for k in group.split(','))
    refs=set(re.findall(r'\\(?:eq|page)?ref\{([^}]+)\}',s))
    assert len(keys)==len(set(keys)) and len(labels)==len(set(labels)),pdf
    assert not (refs-set(labels) or cites-set(keys)),(pdf,refs-set(labels),cites-set(keys))
    print(pdf.name,n,"pages",len(keys),"references",len(labels),"labels checked",flush=True)
    if set(keys)-cites: print("  background references not cited explicitly",sorted(set(keys)-cites))
    if not tex.parent.name.startswith("00-"):
        numpages+=n
        count+=1
print(count,"research drafts",numpages,"pages excluding guides")
