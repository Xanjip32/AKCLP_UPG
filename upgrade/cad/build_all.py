"""Build every new part: print-oriented STL + STEP, STL checks, parts table (JSON) for the README.
Run:  python build_all.py            (all parts)
      python build_all.py top_cap    (selected parts)"""
import json, math, os, sys, numpy as np, cadquery as cq, trimesh
from params import *
import corner_cover as cc, tower_cover as tc, clip_coupon, top_trim as tt, spool_tower as st, effector as ef, power as pw
OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def lay(wp, rx=0, ry=0, rz=0):
    if rx: wp = wp.rotate((0, 0, 0), (1, 0, 0), rx)
    if ry: wp = wp.rotate((0, 0, 0), (0, 1, 0), ry)
    if rz: wp = wp.rotate((0, 0, 0), (0, 0, 1), rz)
    bb = wp.val().BoundingBox()
    return wp.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))


def lay_on_face(wp, normal):
    """rotate so that the given (assembly) direction points down (-Z)."""
    n = np.array(normal, float); n /= np.linalg.norm(n); down = np.array([0, 0, -1.0])
    ax = np.cross(n, down); s = np.linalg.norm(ax); c = float(np.dot(n, down))
    if s > 1e-9:
        wp = wp.rotate((0, 0, 0), tuple(ax / s), math.degrees(math.atan2(s, c)))
    elif c < 0:
        wp = wp.rotate((0, 0, 0), (1, 0, 0), 180)
    return lay(wp)


u = lambda a: np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0])
PARTS = [
    # name, builder, qty, material, print orientation, group, provisional
    ("corner_cover",      lambda: lay(cc.build("C"), rx=180), 2, "PETG", "upside down, top rim on the bed", "1 lower corners", True),
    ("corner_cover_dock", lambda: lay(cc.build_dock("C"), rx=180), 1, "PETG", "upside down, top rim + dock tab on the bed (fit at tower A)", "1 lower corners", True),
    ("clip_coupon",       lambda: lay(clip_coupon.build()), 1, "PETG (same as covers)", "upright as exported, 0.2 mm layers", "0 test", False),
    ("tower_cover_1",     lambda: lay(tc.section(0)), 3, "PETG", "upright, bottom end on the bed", "2 tower covers", True),
    ("tower_cover_2",     lambda: lay(tc.section(1), rx=180), 3, "PETG", "upright, joint plug pointing up", "2 tower covers", True),
    ("tower_cover_3",     lambda: lay(tc.section(2), rx=180), 3, "PETG", "upright, joint plug pointing up", "2 tower covers", True),
    ("top_cap",           lambda: lay(tt.cap("C"), rx=180), 3, "PETG", "roof down", "3 top V1", True),
    ("top_fascia_R",      lambda: lay(tt.fascia("AB", "R"), rx=180), 3, "PETG", "upside down, top lip on the bed", "3 top V1", True),
    ("top_fascia_L",      lambda: lay(tt.fascia("AB", "L"), rx=180), 3, "PETG", "upside down, top lip on the bed", "3 top V1", True),
    ("spool_hub",         lambda: lay(st.hub()), 1, "PETG 40% infill", "flat", "4 top V2", True),
    ("spool_spoke",       lambda: lay(st.spoke(270)), 3, "PETG 40% infill", "flat, foot pad on the bed", "4 top V2", True),
    ("spool_post",        lambda: lay(st.post()), 1, "PETG 40% infill", "flange on the bed", "4 top V2", True),
    ("spool_arm_root",    lambda: lay_on_face(st.arm_root("C"), (1, 0, 0)), 3, "PETG 50% infill", "on its side (bolt holes vertical)", "4 top V2", True),
    ("spool_spacer",      lambda: lay_on_face(st.spacer("C"), (0, -1, 0)), 3, "PETG", "flat", "4 top V2", False),
    ("spool_cone",        lambda: lay_on_face(st.cone("C"), (0, -1, 0)), 6, "PETG", "flange on the bed", "4 top V2", False),
    ("spool_knob",        lambda: lay_on_face(st.knob("C"), (0, -1, 0)), 3, "PETG", "flat face down", "4 top V2", False),
    ("effector",          lambda: lay(ef.plate()), 1, "ASA/ABS (PETG ok)", "plate bottom on the bed", "5 effector", True),
    ("eff_clamp",         lambda: lay(ef.clamp()), 1, "ASA/ABS", "as exported, support under the clamp body (tongue down)", "5 effector", True),
    ("eff_shroud",        lambda: lay(ef.shroud(), rx=180), 1, "ASA/ABS (required, near hot block)", "top face down", "5 effector", True),
    ("probe_bracket",     lambda: lay_on_face(ef.probe_bracket(), (0, 1, 0)), 1, "ASA/PETG", "back of the arm on the bed", "5 effector", True),
    ("psu_strap_1_CA",    lambda: lay(pw.strap_half(0, -1), rx=180), 1, "PETG 50% infill", "rail side down", "6 power", True),
    ("psu_strap_1_BC",    lambda: lay(pw.strap_half(0, 1), rx=180), 1, "PETG 50% infill", "rail side down", "6 power", True),
    ("psu_strap_2_CA",    lambda: lay(pw.strap_half(1, -1), rx=180), 1, "PETG 50% infill", "rail side down", "6 power", True),
    ("psu_strap_2_BC",    lambda: lay(pw.strap_half(1, 1), rx=180), 1, "PETG 50% infill", "rail side down", "6 power", True),
    ("psu_clip",          lambda: lay_on_face(pw.psu_clip(1), (1, 0, 0)), 2, "PETG", "leg flat on the bed", "6 power", True),
    ("psu_term_cover",    lambda: lay(pw.terminal_cover()), 1, "PETG/ASA (V-0 PC-ABS if available)", "bottom wall on the bed", "6 power", True),
    ("inlet_bracket",     lambda: lay_on_face(pw.inlet_bracket(), u(30)), 1, "PETG/ASA", "face plate on the bed", "6 power", True),
    ("psu_strap_2_BC_inlet", lambda: lay_on_face(pw.strap_inlet_combined(), u(30)), 0, "PETG/ASA", "ALTERNATIVE to psu_strap_2_BC + inlet_bracket (one print); face plate on the bed, support under the strap", "6 power (alt)", True),
    ("golf_riser",        lambda: lay(pw.golf_riser()), 3, "PETG 60% infill", "flat", "6 power", True),
]


def stl_check(path):
    m = trimesh.load(path)
    ext = m.extents; xy = m.vertices[:, :2]; c = (xy.max(0) + xy.min(0)) / 2
    r = float(np.max(np.linalg.norm(xy - c, axis=1)))
    return dict(watertight=bool(m.is_watertight), volume_cm3=round(float(m.volume) / 1000, 1),
                bbox=[round(float(e), 1) for e in ext], fits=bool(r <= BED_PRINT_D / 2 and ext[2] <= BED_PRINT_H),
                r_max=round(r, 1), bodies=len(m.split(only_watertight=False)))


if __name__ == "__main__":
    only = sys.argv[1:]
    rows = []
    os.makedirs(f"{OUT}/stl", exist_ok=True); os.makedirs(f"{OUT}/step", exist_ok=True)
    for nm, f, q, mat, ori, grp, prov in PARTS:
        if only and nm not in only:
            continue
        wp = f()
        cq.exporters.export(wp, f"{OUT}/stl/{nm}.stl", tolerance=0.03, angularTolerance=0.1)
        cq.exporters.export(wp, f"{OUT}/step/{nm}.step")
        chk = stl_check(f"{OUT}/stl/{nm}.stl")
        rows.append(dict(name=nm, qty=q, material=mat, orientation=ori, group=grp, provisional=prov, **chk))
        print(nm, chk, flush=True)
    if not only:
        json.dump(rows, open(f"{OUT}/cad/parts.json", "w"), indent=1)
