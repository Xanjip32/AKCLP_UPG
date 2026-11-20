import numpy as np, trimesh
from params import *; import refs, check, power as pw
FOOT_RISER_SAVE = None
parts = refs.frame().split(only_watertight=False)
skr = refs.skr_holder(); sk = refs.skirts()
import params; params.FOOT_RISER = GOLF_RISER
import importlib; importlib.reload(refs)
ft = refs.feet(); flo = refs.floor_plane()
print("floor z", round(params.floor_z(),1), "feet bottom", [round(f.bounds[0][2],1) for f in ft])
P = {f"strap{k}{'BC' if s>0 else 'CA'}": check.tm(pw.strap_half(k, s)) for k in (0,1) for s in (-1,1)}
P["term_cover"] = check.tm(pw.terminal_cover()); P["clipL"] = check.tm(pw.psu_clip(-1)); P["clipR"] = check.tm(pw.psu_clip(1)); P["inlet_bracket"] = check.tm(pw.inlet_bracket())
psu = check.tm(pw.psu_box()); mod, plug = pw.inlet_module(); mod = check.tm(mod); plug = check.tm(plug)
fanair = psu.copy(); fanair.apply_translation((0,0,-PSU_FAN_DOWN_CLEAR))   # air volume under the fan face
fanair = trimesh.creation.box((PSU_L, PSU_W, PSU_FAN_DOWN_CLEAR)); fanair.apply_translation((PSU_CENTER[0], PSU_CENTER[1], -STRAP_T - PSU_H - PSU_FAN_DOWN_CLEAR/2))
refl = [(f"frame{j}", p) for j,p in enumerate(parts)] + [("skr_holder", skr)] + [(f"skirt{i}", s) for i,s in enumerate(sk)] + [(f"foot{i}", f) for i,f in enumerate(ft)] + [("floor", flo)]
rows = []
for k, m in P.items():
    rr = check.report(k, m, refl + [("psu", psu), ("inlet_module", mod), ("plug_env", plug)]); rows += rr
    for r in rr: print(r, flush=True)
rows += check.report("psu", psu, refl); rows += check.report("psu_fan_air", fanair, refl)
rows += check.report("inlet_module", mod, refl); rows += check.report("plug_env", plug, refl)

for r in rows[-40:]:
    if r[0] in ("psu","psu_fan_air","inlet_module","plug_env"): print(r, flush=True)
