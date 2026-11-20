"""Assembly scenes (printer coordinates) + system-level clearance checks."""
import numpy as np, trimesh, cadquery as cq, math, json
from params import *
import refs, check, envelopes, corner_cover as cc, tower_cover as tc, top_trim as tt, spool_tower as st, effector as ef, power as pw
from common import place, vec
T = lambda wp: check.tm(wp, tol=0.25)

def new_parts(top="V1"):
    P = {}
    for k in "ABC":
        P[f"corner_cover_{k}"] = T(place(cc.build_dock("C") if k == "A" else cc.build("C"), k))
        for i, s in enumerate(tc.build_all()): P[f"tower_cover_{k}{i+1}"] = T(place(s, k))
        P[f"top_cap_{k}"] = T(place(tt.cap("C"), k))
    for sd in ("AB", "BC", "CA"):
        for h in "LR": P[f"fascia_{sd}_{h}"] = T(tt.fascia(sd, h))
    for k in (0, 1):
        for s in (-1, 1): P[f"strap{k+1}_{'BC' if s > 0 else 'CA'}"] = T(pw.strap_half(k, s))
    P["psu_clip_L"] = T(pw.psu_clip(-1)); P["psu_clip_R"] = T(pw.psu_clip(1))
    P["psu_term_cover"] = T(pw.terminal_cover()); P["inlet_bracket"] = T(pw.inlet_bracket())
    if top == "V2":
        P["spool_hub"] = T(st.hub()); P["spool_post"] = T(st.post())
        for a in (270, 30, 150): P[f"spoke_{a}"] = T(st.spoke(a))
        for k in "ABC":
            P[f"arm_root_{k}"] = T(st.arm_root(k)); P[f"cone_in_{k}"] = T(st.cone(k, True)); P[f"cone_out_{k}"] = T(st.cone(k, False))
            P[f"knob_{k}"] = T(st.knob(k)); P[f"spacer_{k}"] = T(st.spacer(k))
    return P

def risers():
    out = []
    for k in "ABC":
        m = T(pw.golf_riser()); a = TOWER_ANG[k]; u = vec(a); t = np.cross([0,0,1.0], u)
        # riser local: holes on x axis at y=0, tip towards -y; installed under the corner: z 0..-22, tip outward
        M = np.eye(4); M[:3,0] = t; M[:3,1] = -u; M[:3,2] = [0,0,1.0]; M[:3,3] = u*FOOT_HOLE_ROW_D + np.array([0,0,-GOLF_RISER])
        m.apply_transform(M); out.append(m)
    return out

def bought(top="V1"):
    B = {}
    B["psu"] = T(pw.psu_box()); mod, plug = pw.inlet_module(); B["inlet_module"] = T(mod)
    if top == "V2":
        for k in "ABC":
            B[f"spool_{k}"] = T(st.spool(k)); B[f"rod_{k}"] = T(st.rod(k)[0])
    return B

# ---------- delta kinematics for arm envelopes ----------
def carriage_z(eff_xy, z_joint, tower):
    u = vec(TOWER_ANG[tower]); cj = u*CARR_JOINT_R; ej = np.array([eff_xy[0], eff_xy[1], 0]) + u*EFF_JOINT_R
    d = np.linalg.norm((cj - ej)[:2]); return z_joint + math.sqrt(ARM_L**2 - d**2), cj, ej
def arms(eff_xy, z_plate):
    """6 arm cylinders (dia 8 incl. ball cups) for effector plate bottom at z_plate."""
    out = []; zj = z_plate + EFF_BLOCK/2
    for k in "ABC":
        zc, cj, ej = carriage_z(eff_xy, zj, k); t = np.cross([0,0,1.0], vec(TOWER_ANG[k]))
        for s in (-1, 1):
            p0 = ej + t*s*EFF_JOINT_SP/2 + np.array([0,0,zj]); p1 = cj + t*s*EFF_JOINT_SP/2 + np.array([0,0,zc])
            out.append(trimesh.creation.cylinder(radius=4.0, segment=[p0, p1], sections=16))
    return out

def effector_meshes(eff_xy=(0,0), nozzle_above_bed=30.0, probe="deployed"):
    zp = BED_Z_TOP + nozzle_above_bed - ef.Z_TIP
    off = np.array([eff_xy[0], eff_xy[1], zp])
    v6, blk, noz = ef.v6()
    M = {"effector": ef.plate(), "eff_clamp": ef.clamp(), "eff_shroud": ef.shroud(), "v6": v6, "heater_block": blk, "nozzle": noz}
    out = {k: T(w.translate(tuple(off))) for k, w in M.items()}
    pb = ef.probe_bracket(); sw = ef.switch_body(ef.Z_TIP - PROBE_DEPLOY)
    if probe == "deployed":
        out["probe_bracket"] = T(pb.translate(tuple(off))); out["switch"] = T(sw.translate(tuple(off)))
    return out, zp

def stowed_probe():
    """probe bracket parked on the corner-cover dock at tower A."""
    pb = ef.probe_bracket(); sw = ef.switch_body(ef.Z_TIP - PROBE_DEPLOY)
    edge, z0 = cc.dock_edge("A"); rot = TOWER_ANG["A"] - PROBE_SIDE_ANG
    e0 = vec(PROBE_SIDE_ANG)*ef.EDGE_R
    def tf(w):
        w = w.translate(tuple(-e0)).rotate((0,0,0), (0,0,1), rot).translate((edge[0], edge[1], z0))
        return T(w)
    return tf(pb), tf(sw)
