"""Assembly images. New parts = red, existing printed parts = black/yellow, aluminium frame = silver,
bought parts = blue-grey, spools = teal."""
import numpy as np, trimesh, sys
from params import *
import params; params.FOOT_RISER = GOLF_RISER
import importlib, refs; importlib.reload(refs)
import assembly as A, render as R
OUT = "/root/up/img"
def fine(m, e=18.0, dec=None):
    if dec and len(m.faces) > dec:
        try: m = m.simplify_quadric_decimation(face_count=dec)
        except Exception: pass
    v, f = trimesh.remesh.subdivide_to_size(m.vertices, m.faces, max_edge=e, max_iter=8)
    return trimesh.Trimesh(v, f, process=False)
RED, BLK, SIL, YEL, BLU, TEAL, ORG = "#c0392b", "#262626", "#b8bcc2", "#d4ac0d", "#5d6d7e", "#48a9a6", "#e67e22"
frame = [fine(p, 25, 2500) for p in refs.frame().split(only_watertight=False)]
skirts = [fine(s, 12, 3000) for s in refs.skirts()]
feet = [fine(f, 10, 1500) for f in refs.feet()]
risers = [fine(r, 12) for r in A.risers()]
skr = fine(refs.skr_holder(), 15, 3000)
def cable(pts, r=2.5):
    return [trimesh.creation.cylinder(radius=r, segment=[pts[i], pts[i+1]], sections=10) for i in range(len(pts)-1)]
def base_items():
    return [(m, SIL) for m in frame] + [(m, BLK) for m in skirts] + [(m, YEL) for m in feet] + [(m, RED) for m in risers] + [(skr, BLK)]
def scene(top):
    P = A.new_parts(top); B = A.bought(top)
    items = base_items() + [(fine(m, 15), RED) for k, m in P.items()]
    for k, m in B.items():
        items.append((fine(m, 15), TEAL if k.startswith("spool") else BLU))
    em, zp = A.effector_meshes((0, 0), 120.0, probe="none")
    for k, m in em.items(): items.append((fine(m, 10), ORG if k in ("heater_block",) else (SIL if k in ("v6", "nozzle") else RED)))
    for a in A.arms((0, 0), zp): items.append((a, "#7f8c8d"))
    pb, sw = A.stowed_probe(); items += [(fine(pb, 8), RED), (fine(sw, 8), "#1f4fa0")]
    return items, P, B
LIM = ((-260, -260, -80), (260, 260, 840))
if "v1" in sys.argv or len(sys.argv) == 1:
    items, P, B = scene("V1")
    R.render(items, f"{OUT}/assembly_V1.png", views=((18, -62), (18, 118)), lim=LIM, titles=["V1 - front (towers A left, B right)", "V1 - rear (tower C)"], zoom=1.1, hscale=1.4,
             labels=[((-215, -125, 760), "A"), ((215, -125, 760), "B"), ((0, 250, 760), "C")], size=8, dpi=85,
             sup="DVF-ACLP upgrade - top V1 (cosmetic). Red = new parts, black/yellow = your printed skirts, holder, feet")
if "v2" in sys.argv or len(sys.argv) == 1:
    items, P, B = scene("V2")
    R.render(items, f"{OUT}/assembly_V2.png", views=((18, -62), (38, 30)), lim=((-260, -260, -80), (260, 260, 920)), titles=["V2 - front", "V2 - top / spool arms"], zoom=1.1, hscale=1.4,
             labels=[((-215, -125, 760), "A"), ((215, -125, 760), "B"), ((0, 250, 760), "C")], size=8, dpi=85,
             sup="DVF-ACLP upgrade - top V2 (three spool holders, 1.3 kg spools shown)")
if "base" in sys.argv or len(sys.argv) == 1:
    P = A.new_parts("V1"); B = A.bought("V1"); mod, plug = A.pw.inlet_module()
    keep = [k for k in P if k.startswith(("corner", "strap", "psu", "inlet"))]
    items = [(m, SIL) for m in frame if m.bounds[1][2] < 100] + [(m, BLK) for m in skirts] + [(m, YEL) for m in feet] + [(m, RED) for m in risers] + [(skr, BLK)]
    items += [(fine(P[k], 12), RED) for k in keep] + [(fine(B["psu"], 15), BLU), (fine(B["inlet_module"], 8), "#17202a"), (fine(A.T(plug), 10), "#aab7b8")]
    # cable routes: inlet -> terminal cover mains slot (L/N/PE, brown), PE ring lug to frame (green), DC up to the board (red)
    pc, n, t = A.pw.strap_pad(1, 1)
    inlet_back = n*(RAIL_OUTER_D + SKIRT_D - 31.5) + t*(np.dot(pc, t) + A.pw.INLET_SHIFT) + np.array([0, 0, -STRAP_T - A.pw.INLET_H/2])
    hood_m = np.array([PSU_W/2 + 4, PSU_L/2 - 8 + 3, -26.0])
    items += [(c, "#8e5b2a") for c in cable([inlet_back, inlet_back - n*15, hood_m + np.array([8, 0, 0]), hood_m])]
    pe = np.array([PSU_W/2 + 4, 80.0 + 12, -10.0]); items += [(c, "#27ae60") for c in cable([hood_m + np.array([0, -4, 6]), pe, pe + np.array([20, 10, 0])], 1.6)]
    dc0 = np.array([-PSU_W/2 - 4, PSU_L/2 - 5, -26.0]); items += [(c, "#e74c3c") for c in cable([dc0, dc0 + np.array([-10, -10, 0]), np.array([-70.0, 70.0, -6]), np.array([-40.0, 60.0, 8])], 2.0)]
    R.render(items, f"{OUT}/base_power.png", views=((-35, -60), (-35, 60), (-88, -90)), lim=((-230, -230, -160), (230, 230, 120)),
             titles=["underside - front", "underside - side B-C (inlet)", "underside - plan from below"], size=7, dpi=85,
             sup="Base: PSU on 2 straps + clips + terminal cover, inlet under the B-C skirt, 22 mm golf risers. Brown = mains, green = PE, red = 12 V")
if "eff" in sys.argv or len(sys.argv) == 1:
    em, zp = A.effector_meshes((0, 0), 0.5)
    items = [(fine(m, 6), {"heater_block": ORG, "v6": SIL, "nozzle": YEL, "switch": "#1f4fa0"}.get(k, RED if k != "effector" else BLK)) for k, m in em.items()]
    for a in A.arms((0, 0), zp): items.append((a, "#7f8c8d"))
    bed = trimesh.creation.cylinder(radius=60, height=2, sections=60); bed.apply_translation((0, 0, BED_Z_TOP - 1)); items.append((bed, "#95a5a6"))
    c = np.array([0, 0, zp]); lim = ((c[0]-55, c[1]-55, BED_Z_TOP - 5), (c[0]+55, c[1]+55, zp + 60))
    R.render(items, f"{OUT}/effector_deployed.png", views=((8, -60), (8, -150), (80, -90)), lim=lim, titles=["probe deployed - front", "side (lever 3.0 mm below nozzle)", "top"], size=6, dpi=90,
             sup="E3D V6 effector, groove clamp + cable post, ASA shroud (3010 + 4010), clip-on microswitch probe")
    pb, sw = A.stowed_probe(); P = A.new_parts("V1")
    items = [(m, SIL) for m in frame if m.bounds[1][2] < 120 and m.centroid[0] < 0 and m.centroid[1] < 0] + [(m, BLK) for m in skirts[:1] + skirts[-1:]] + [(feet[0], YEL), (risers[0], RED)]
    items += [(fine(P["corner_cover_A"], 8), RED), (fine(P["tower_cover_A1"], 8), RED), (fine(pb, 6), "#922b21"), (fine(sw, 6), "#1f4fa0")]
    uA = A.vec(TOWER_ANG["A"]); c = uA*200
    R.render(items, f"{OUT}/probe_stowed.png", views=((12, 210), (12, 255)), lim=((c[0]-90, c[1]-90, -80), (c[0]+90, c[1]+90, 110)), titles=["probe parked on the tower A corner-cover dock", "side"], size=6, dpi=90)
