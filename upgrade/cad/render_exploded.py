import numpy as np, trimesh
from params import *
import params; params.FOOT_RISER = GOLF_RISER
import importlib, refs; importlib.reload(refs)
import assembly as A, render as R
from render_assembly import fine, frame, skirts, feet, risers, skr, RED, BLK, SIL, YEL, BLU, TEAL
P = A.new_parts("V2"); B = A.bought("V2")
def mv(m, v): m = m.copy(); m.apply_translation(v); return m
items = [(m, SIL) for m in frame] + [(m, BLK) for m in skirts] + [(m, BLK) for m in [skr]]
lab = []
for k in "ABC":
    u = A.vec(TOWER_ANG[k])
    items.append((mv(fine(P[f"corner_cover_{k}"], 15), u*70), RED))
    for i in (1, 2, 3): items.append((mv(fine(P[f"tower_cover_{k}{i}"], 15), u*55 + np.array([0, 0, (i-1)*25])), RED))
    items.append((mv(fine(P[f"top_cap_{k}"], 15), u*40 + np.array([0, 0, 90])), RED))
    j = "ABC".index(k)
    items.append((mv(feet[j], np.array([0, 0, -70])), YEL)); items.append((mv(risers[j], np.array([0, 0, -35])), RED))
for sd, a in (("AB", 270), ("BC", 30), ("CA", 150)):
    for h in "LR": items.append((mv(fine(P[f"fascia_{sd}_{h}"], 15), A.vec(a)*45 + np.array([0, 0, 60])), RED))
for k in [k for k in P if k.startswith(("spool_", "spoke_", "arm_root", "cone", "knob", "spacer"))]:
    items.append((mv(fine(P[k], 15), np.array([0, 0, 170])), RED))
for k in "ABC": items.append((mv(fine(B[f"spool_{k}"], 20), np.array([0, 0, 170]) + A.vec(TOWER_ANG[k])*60), TEAL))
for k in [k for k in P if k.startswith(("strap", "psu_", "inlet"))]:
    items.append((mv(fine(P[k], 12), np.array([0, 0, -120])), RED))
items.append((mv(fine(B["psu"], 15), np.array([0, 0, -200])), BLU))
lab = [((-300, -170, -30), "1 risers + feet"), ((-300, -170, 40), "2 corner covers"), ((-280, -150, 330), "3 tower covers (1-2-3, bottom up)"),
       ((-260, -150, 760), "4 top caps + fascia (V1)"), ((0, -60, 1000), "5 V2: spider, post, arms, spools"), ((60, -260, -170), "6 straps, PSU, clips, cover, inlet")]
R.render(items, "/root/up/img/exploded.png", views=((14, -62),), lim=((-330, -330, -280), (330, 330, 1080)), labels=lab, size=11, zoom=1.05, hscale=1.25, dpi=85,
         sup="Exploded installation view - install in the numbered order (see README)")
