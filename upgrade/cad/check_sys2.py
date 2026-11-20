import numpy as np, json, itertools
from params import *
import params; params.FOOT_RISER = GOLF_RISER
import importlib, refs; importlib.reload(refs)
import assembly as A, check, spool_tower as st
frame = refs.frame().split(only_watertight=False)
REF = [(f"frame{i}", p) for i, p in enumerate(frame)]
T = A.T
caps = {f"top_cap_{k}": T(A.place(A.tt.cap("C"), k)) for k in "ABC"}
fas = {f"fascia_{sd}_{h}": T(A.tt.fascia(sd, h)) for sd in ("AB","BC","CA") for h in "LR"}
V2 = {"spool_hub": T(st.hub()), "spool_post": T(st.post())}
for a in (270, 30, 150): V2[f"spoke_{a}"] = T(st.spoke(a))
for k in "ABC":
    V2[f"arm_root_{k}"] = T(st.arm_root(k)); V2[f"cone_in_{k}"] = T(st.cone(k, True)); V2[f"cone_out_{k}"] = T(st.cone(k, False))
    V2[f"knob_{k}"] = T(st.knob(k)); V2[f"spacer_{k}"] = T(st.spacer(k)); V2[f"rod_{k}"] = T(st.rod(k)[0]); V2[f"spool_{k}"] = T(st.spool(k))
rows = []; items = list(V2.items())
for i, (n, m) in enumerate(items):
    others = [(n2, m2) for j, (n2, m2) in enumerate(items) if j > i]
    # intended fits: spool on cones, rod in parts -> skip those pairs
    others = [(n2, m2) for n2, m2 in others if not ({n.split('_')[0], n2.split('_')[0]} <= {"rod","cone","knob","spacer","arm","spool"} and n[-1] == n2[-1])]
    rows += check.report(n, m, REF + list(caps.items()) + list(fas.items()) + others)
bad = [r for r in rows if r[4] != "OK"]
print("V2 pairs", len(rows), "problems", len(bad))
for r in bad: print("  ", r)
for k in "ABC":
    sp = V2[f"spool_{k}"]; u = A.vec(TOWER_ANG[k]); res = []
    for d in range(10, 111, 10):
        s2 = sp.copy(); s2.apply_translation(u*d)
        hits = [n for n, m in list(V2.items()) + list(caps.items()) + list(fas.items()) + REF if n[-1] != k or not n.startswith(("cone_out","knob","spool","rod","cone_in")) if check.ivol(s2, m) > 0.5]
        if hits: res.append((d, hits))
    print("spool removal", k, "clear over 110 mm" if not res else res)
for a, b in itertools.combinations("ABC", 2):
    print("spool gap", a, b, round(check.mindist(V2[f"spool_{a}"], V2[f"spool_{b}"], pad=40), 1))
print("spool to caps/fascia min", round(min(check.mindist(V2[f"spool_{k}"], m, pad=40) for k in "ABC" for m in list(caps.values()) + list(fas.values())), 1))
# effector & arms
for name, xy in [("centre", (0,0)), ("edge_C", tuple(A.vec(90)[:2]*100)), ("edge_A", tuple(A.vec(210)[:2]*100)), ("edge_AB", tuple(A.vec(270)[:2]*100)), ("edge_BC", tuple(A.vec(30)[:2]*100))]:
    em, zp = A.effector_meshes(xy, 0.5); arms = A.arms(xy, zp)
    d_arm = min(check.mindist(a, em[k], pad=20) for a in arms for k in ("probe_bracket", "switch"))
    d_arm_eff = min(check.mindist(a, em[k], pad=20) for a in arms for k in ("eff_shroud", "eff_clamp"))
    trig = em["switch"].bounds[0][2]; noz = em["nozzle"].bounds[0][2]; pr = np.linalg.norm(em["switch"].centroid[:2])
    print(f"eff {name}: arm->probe {d_arm:.1f}  arm->shroud/clamp {d_arm_eff:.1f}  nozzle-trigger {noz-trig:.2f}  probe lever radius {pr:.1f}")
pb, sw = A.stowed_probe(); cA = T(A.place(A.cc.build_dock("C"), "A"))
print("stowed probe:", check.report("probe_stowed", pb, REF + [("corner_cover_A", cA)]), check.report("switch_stowed", sw, REF + [("corner_cover_A", cA)]))
print("stowed switch lowest z", round(sw.bounds[0][2],1))
