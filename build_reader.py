"""Assemble the guide and 14 PDFs. Preserve all resolved LaTeX destinations.
Run after build_papers.py, using PyMuPDF 1.28.2 or compatible.
"""
from pathlib import Path
import pymupdf as pdf
from collections import Counter

root=Path(__file__).resolve().parent
items=[
  ("Review guide",[(0,"Which papers to review first")]),
  ("Ordinary and mixed approximation",[
     (1,"Exact orders at all primes"),
     (9,"Counting on prime-divisible grids"),
     (2,"Fourier spectra and compact supports"),
     (4,"Fourier decay and absolute non-normality"),
     (10,"All limits of counts with congruence conditions")]),
  ("The joint spectrum and dimension",[
     (3,"The large finite part of the mixed intermediate spectrum"),
     (5,"Least dilations on the Dirichlet fibre"),
     (11,"Recurrence and logarithmic frequencies"),
     (12,"Dimension from limiting trajectories of successive minima"),
     (14,"Prescribing successive minima to a given accuracy"),
     (13,"Excursion frequencies and dimension")]),
  ("Probability and arithmetic transport",[
     (7,"Recovering lattice orbits from two transport costs"),
     (6,"One perturbation detects arithmetic errors"),
     (8,"Rare perturbations and recovery of a summand law")])]
files={int(p.parent.name[:2]):p for p in root.glob('[0-9][0-9]-*/*.pdf')}
assert sorted(i for _,group in items for i,_ in group)==sorted(files)
ink=(.07,.24,.34)
sea=(0,.40,.38)
soft=(.82,.88,.90)
muted=(.28,.37,.45)
out=pdf.open()
out.new_page(width=595.276,height=841.89)
toc=[[1,"Contents",1]]
loc={}
internal=[]
external=[]
for heading,group in items:
    for i,title in group:
        with pdf.open(files[i]) as src:
            base=len(out)
            out.insert_pdf(src,links=False,annots=False)
            loc[i]=(base,len(src))
            toc.append([1,f"{i:02}   {title}",base+1])
            for level,label,pg in src.get_toc():
                assert 1<=pg<=len(src)
                toc.append([level+1,label,base+pg])
            for page in src:
                for link in page.get_links():
                    frm=base+page.number
                    rect=link['from']
                    if link['kind']==pdf.LINK_URI:
                        external.append((frm,rect,link["uri"]))
                    else:
                        assert link['kind']==pdf.LINK_NAMED and "to" in link
                        dest=link['page']
                        assert 0<=dest<len(src)
                        # PDF named destinations use bottom-left coordinates.
                        pos=pdf.Point(link['to'])*src[dest].transformation_matrix
                        internal.append((frm,rect,base+dest,pos))
print(len(internal),"source cross-references,",len(external),"external links")
for a,rect,uri in external:
    out[a].insert_link(dict(kind=pdf.LINK_URI,uri=uri,**{"from":rect}))

front=out[0]
def line(y):
    front.draw_line((48,y),(547,y),color=soft,width=.55)

def put(x,y,text,size=10,color=ink,font="helv"):
    front.insert_text((x,y),text,fontsize=size,fontname=font,color=color)

put(48,43,"RESEARCH DRAFTS      /      MATHEMATICS",9,sea,"hebo")
put(451,43,"29 DECEMBER 2026",9,muted)
line(55)
put(48,97,"Approximation and transport",30,ink,"hebo")
put(48,121,"Robin Gounder",12,ink,"hebo")
put(137,116,"1",8,sea,"hebo")
put(151,121,"and Samuel Schmidt",12,ink,"hebo")
put(272,116,"1,2",8,sea,"hebo")
put(48,141,"1  Vaionex Corporation       2  Cornell University",10,ink)
put(339,141,"Correspondence   robin@vaionex.com",10,sea)
external.append((0,pdf.Rect(419,128,514,146),"mailto:robin@vaionex.com"))
front.insert_link(dict(kind=pdf.LINK_URI,uri=external[-1][2],**{"from":external[-1][1]}))
put(48,166,"Fourteen manuscripts and a guide to their main claims, dependencies and evidence.",12,muted,"tiro")
put(48,185,"Select a title to open it. Use the contents link on any page to return.",10,muted)
put(494,185,"PAGE",9,sea,"hebo")
y=196
for heading,group in items:
    y+=27
    put(48,y,heading,14,ink,"hebo")
    y+=10
    for i,title in group:
        base,n=loc[i]
        y+=23
        put(49,y,f"{i:02}",10,sea,"hebo")
        put(82,y,title,11,ink)
        label=("%d-%d"%(base+1,base+n))
        put(541-pdf.get_text_length(label,fontsize=10),y,label,10,sea)
        line(y+6)
        internal.append((0,pdf.Rect(45,y-15,548,y+5),base,pdf.Point(0,0)))
    y+=4
assert y<746,y
front.draw_rect(pdf.Rect(48,731,547,800),color=None,fill=(.92,.96,.96))
put(61,751,"AI disclosure and review status",9,sea,"hebo")
put(61,769,"Independent mathematical review is pending. The recorded Lean replays cover selected claims.",10,ink)
put(61,786,"OpenAI Codex helped develop the arguments, write the drafts and prepare the checks.",10,ink)
for i in range(1,len(out)):
    page=out[i]
    y=page.rect.height-20
    page.insert_text((25,y),"CONTENTS",fontsize=7.6,fontname="hebo",color=sea)
    page.insert_text((511,y),f"{i+1}   /   {len(out)}",fontsize=7.6,fontname="helv",color=muted)
    internal.append((i,pdf.Rect(20,y-12,80,y+4),0,pdf.Point(0,0)))
for a,rect,b,pos in internal:
    out[a].insert_link(dict(kind=pdf.LINK_GOTO,page=b,to=pos,**{"from":rect}))
out.set_toc(toc,collapse=1)
out.set_metadata(dict(author="Robin Gounder and Samuel Schmidt",title="Approximation and transport | Collected research drafts",subject="Public research drafts, 29 December 2026"))
target=root/"Collected-Drafts.pdf"
out.save(target,garbage=4,deflate=True)
out.close()
with pdf.open(target) as reader:
    assert len(reader)==sum(n for _,n in loc.values())+1
    assert len(reader.get_toc())==len(toc)
    ii=sorted((a,b,r.y0,p.y) for a,r,b,p in internal)
    seen=[]
    ee=Counter((a,u) for a,r,u in external)
    for page in reader:
        assert len(page.get_text().strip())>60
        for link in page.get_links():
            if link['kind']==pdf.LINK_URI:
                ee[page.number,link['uri']]-=1
            else:
                assert link["kind"]==pdf.LINK_GOTO
                seen.append((page.number,link["page"],link["from"].y0,link['to'].y))
    assert not any(ee.values()),ee.most_common(3)
    assert len(ii)==len(seen)
    for u,v in zip(ii,sorted(seen)):
        assert u[:2]==v[:2] and max(abs(u[2]-v[2]),abs(u[3]-v[3]))<0.01,(u,v)
    print(len(reader),"pages,",len(toc),"bookmarks,",len(internal),"internal links checked.")
    for i,(start,count) in loc.items():
        print(f"{i:02}",files[i].name,start+1,start+count)
    (root/"build").mkdir(exist_ok=True)
    reader[0].get_pixmap().save(root/"build"/"contents.png")
