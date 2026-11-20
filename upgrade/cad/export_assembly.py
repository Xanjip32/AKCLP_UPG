"""Assembly STEP (printer coordinates): stock frame model + all new parts (+ bought-part envelopes)."""
import cadquery as cq, numpy as np
from params import *
import corner_cover as cc, tower_cover as tc, top_trim as tt, spool_tower as st, effector as ef, power as pw
from common import place
def frame():
    f = cq.importers.importStep("/mnt/user-data/uploads/DV_AKLP/.workrefs/Anycubic Kossel Linear Plus Frame CAD Model - 2965780/files/anycubic_kossel_linear_plus.stp")
    return f.rotate((0,0,0), (1,0,0), 90).translate((0, 173.2, 0))   # model Y-up -> Z-up, bed axis at origin
def build(top):
    a = cq.Assembly(name=f"DVF_ACLP_upgrade_{top}")
    a.add(frame(), name="stock_frame_ref", color=cq.Color(0.72, 0.74, 0.76))
    red = cq.Color(0.75, 0.22, 0.17); blu = cq.Color(0.36, 0.43, 0.49)
    for k in "ABC":
        a.add(place(cc.build_dock("C") if k == "A" else cc.build("C"), k), name=f"corner_cover_{k}", color=red)
        for i, s in enumerate(tc.build_all()): a.add(place(s, k), name=f"tower_cover_{k}{i+1}", color=red)
        a.add(place(tt.cap("C"), k), name=f"top_cap_{k}", color=red)
    for sd in ("AB", "BC", "CA"):
        for h in "LR": a.add(tt.fascia(sd, h), name=f"fascia_{sd}_{h}", color=red)
    for k in (0, 1):
        for s in (-1, 1): a.add(pw.strap_half(k, s), name=f"psu_strap_{k+1}_{'BC' if s > 0 else 'CA'}", color=red)
    a.add(pw.psu_clip(-1), name="psu_clip_L", color=red); a.add(pw.psu_clip(1), name="psu_clip_R", color=red)
    a.add(pw.terminal_cover(), name="psu_term_cover", color=red); a.add(pw.inlet_bracket(), name="inlet_bracket", color=red)
    a.add(pw.psu_box(), name="PSU_envelope", color=blu); a.add(pw.inlet_module()[0], name="inlet_module_envelope", color=blu)
    zp = BED_Z_TOP + 30 - ef.Z_TIP
    for nm, w in [("effector", ef.plate()), ("eff_clamp", ef.clamp()), ("eff_shroud", ef.shroud()), ("probe_bracket_deployed", ef.probe_bracket()),
                  ("switch_deployed", ef.switch_body(ef.Z_TIP - PROBE_DEPLOY))]:
        a.add(w.translate((0, 0, zp)), name=nm, color=red if "switch" not in nm else blu)
    v6, blk, noz = ef.v6()
    for nm, w in [("V6_envelope", v6), ("heater_block_sock", blk), ("nozzle", noz)]: a.add(w.translate((0, 0, zp)), name=nm, color=blu)
    if top == "V2":
        a.add(st.hub(), name="spool_hub", color=red); a.add(st.post(), name="spool_post", color=red)
        for ang in (270, 30, 150): a.add(st.spoke(ang), name=f"spool_spoke_{ang}", color=red)
        for k in "ABC":
            for nm, w in [("arm_root", st.arm_root(k)), ("spacer", st.spacer(k)), ("cone_in", st.cone(k, True)), ("cone_out", st.cone(k, False)), ("knob", st.knob(k))]:
                a.add(w, name=f"{nm}_{k}", color=red)
            a.add(st.rod(k)[0], name=f"M8_rod_{k}", color=blu); a.add(st.spool(k), name=f"spool_{k}_envelope", color=cq.Color(0.28, 0.66, 0.65))
    return a
if __name__ == "__main__":
    for top in ("V1", "V2"):
        build(top).save(f"/root/up/step/assembly_{top}.step"); print("saved", top)
    print("rod length mm", round(st.rod("A")[1], 1))
