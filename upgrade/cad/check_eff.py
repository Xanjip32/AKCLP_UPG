import numpy as np, trimesh
from params import *; import effector as e, check, render
v6, blk, noz = e.v6()
P = {"plate": e.plate(), "clamp": e.clamp(), "shroud": e.shroud(), "probe": e.probe_bracket()}
S = e.switch_body(e.Z_TIP - PROBE_DEPLOY)
M = {k: check.tm(w) for k, w in P.items()}
R = {"v6": check.tm(v6), "heater_block+sock": check.tm(blk), "nozzle": check.tm(noz), "switch": check.tm(S)}
rows=[]
for k, m in M.items():
    refl = [(n, r) for n, r in R.items()] + [(n2, M[n2]) for n2 in M if n2 != k]
    rows += check.report(k, m, refl)
for r in rows: print(r)
print("probe->heater block min dist", round(check.mindist(M["probe"], R["heater_block+sock"]),1))
print("shroud->heater block", round(check.mindist(M["shroud"], R["heater_block+sock"]),1))
sw = R["switch"]; print("switch lowest z", round(sw.bounds[0][2],2), "nozzle tip", round(e.Z_TIP,2), "-> trigger below nozzle by", round(e.Z_TIP - sw.bounds[0][2],2))
items = [(M["plate"],"#2b2b2b"),(M["clamp"],"#c0392b"),(M["shroud"],"#3a3a3a"),(M["probe"],"#c0392b"),(R["v6"],"#b0b4ba"),(R["heater_block+sock"],"#d35400"),(R["nozzle"],"#d4ac0d"),(sw,"#1f4fa0")]
render.render(items, "/root/up/img/effector.png", views=((20,-60),(15,-120),(85,-90)), titles=["front-right","front-left","top"])
