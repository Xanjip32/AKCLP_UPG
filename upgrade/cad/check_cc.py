import sys, numpy as np, trimesh
from params import *; import refs, check, render, corner_cover as cc
from common import place
fr = refs.frame(); parts = fr.split(only_watertight=False)
print("frame bodies", len(parts))
sk = refs.skirts(); ft = refs.feet()
covers = {k: check.tm(place(cc.build("C"), k)) for k in "ABC"}
rows=[]
for k, m in covers.items():
    refl = [(f"frame{i}", p) for i,p in enumerate(parts)] + [(f"skirt{i}", s) for i,s in enumerate(sk)] + [(f"foot{j}", f) for j,f in zip("ABC",ft)]
    rows += check.report(f"cover_{k}", m, refl)
for r in rows: print(r)
items = [(render.dec(p,3000),"#b8bcc2") for p in parts] + [(render.dec(s,4000),"#202020") for s in sk] + [(render.dec(f,1500),"#d8b030") for f in ft] + [(m,"#c0392b") for m in covers.values()]
render.render(items, "/root/up/img/cc_C.png", views=((20,60),(20,120),(60,90)), lim=((-60,130,-60),(60,250,80)), titles=["C right","C left","C top"])
render.render(items, "/root/up/img/cc_base.png", views=((25,-60),), lim=((-250,-250,-60),(250,250,200)), labels=[((-190,-115,80),"A"),((190,-115,80),"B"),((0,225,80),"C")])
