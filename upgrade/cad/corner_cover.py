"""Lower tower corner cover - closes the gap between the printed DV skirts around each tower.
Uses the measured skirt end cross-section, mitred around an angular DV-style nose.
Modelled for tower C, identical part for A and B (rotate 120 deg)."""
import numpy as np, cadquery as cq
from params import *
from common import *

def side_dir_to_tower(n, u):
    C = u * TOWER_R; t = C - n * np.dot(C, n); return t / np.linalg.norm(t)

def path_pts(tower="C", back_off=0.0):
    u = vec(TOWER_ANG[tower]); n1, n2 = side_normals(tower)
    t1 = side_dir_to_tower(n1, u); t2 = side_dir_to_tower(n2, u)
    d = RAIL_OUTER_D + back_off
    P0 = n2*d + t2*(SKIRT_HALF_SPAN + CLR_GAP)
    P1 = line_isect(n2, d, u, CC_NOSE_D + back_off)
    P2 = line_isect(u, CC_NOSE_D + back_off, n1, d)
    P3 = n1*d + t1*(SKIRT_HALF_SPAN + CLR_GAP)
    return [P0, P1, P2, P3], [n2, u, n1], (t1, t2)

def boss(n, t, along, h, z0):
    """skirt-style M4 boss: dia 11, hole 4.5, counterbore 8.8 x 10 from front."""
    base = n * RAIL_OUTER_D + t * along + np.array([0, 0, z0 + h])
    pl = cq.Plane(origin=tuple(base), xDir=tuple(t), normal=tuple(n))
    b = cq.Workplane(pl).circle(5.5).extrude(SKIRT_D - 0.5)
    if CC_KEY:   # key rib into the rail slot (horizontal), 12 long, slot width - fit
        b = b.union(cq.Workplane(pl).rect(12, SLOT_W - 2*CLR_FIT/2 - 0.2).extrude(-1.5))
    hole = cq.Workplane(pl).workplane(offset=-2).circle(2.25).extrude(SKIRT_D + 4)
    cb = cq.Workplane(pl).workplane(offset=SKIRT_D - 10).circle(4.4).extrude(12)
    return b, hole.union(cb)

def build(tower="C"):
    pts, ns, (t1, t2) = path_pts(tower)
    body = mitered_sweep(SKIRT_PROFILE, pts, ns, z0=SKIRT_BOTTOM_Z)
    cuts = []
    for n, t in ((ns[2], t1), (ns[0], t2)):
        for rz in RAIL_Z:
            b, c = boss(n, t, CC_BOSS_ALONG, rz - SKIRT_BOTTOM_Z, SKIRT_BOTTOM_Z)
            body = body.union(b); cuts.append(c)
    for c in cuts: body = body.cut(c)
    return body

if __name__ == "__main__":
    b = build("C"); bb = b.val().BoundingBox()
    print("bbox", round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), "vol", round(b.val().Volume()), "valid", b.val().isValid())
    export(b, "corner_cover")

DOCK_TAB_OUT = 14.0
DOCK_Z0 = SKIRT_BOTTOM_Z + SKIRT_H - EFF_T        # tab flush with the cover top (prints on the bed), 7 thick like the effector plate
def build_dock(tower="C"):
    """corner cover variant with a probe parking tab on the nose (consolidates the dock into the cover)."""
    b = build(tower); u = vec(TOWER_ANG[tower]); t = np.cross([0,0,1.0], u)
    r0 = CC_NOSE_D + SKIRT_D - 1.0
    pl = cq.Plane(origin=tuple(u*(r0 + DOCK_TAB_OUT/2) + np.array([0,0,DOCK_Z0])), xDir=tuple(t), normal=(0,0,1))
    tab = cq.Workplane(pl).rect(30, DOCK_TAB_OUT + 2).extrude(EFF_T).edges("|Z").fillet(2)
    # gusset under the tab
    g = cq.Workplane(cq.Plane(origin=tuple(u*r0 + np.array([0,0,DOCK_Z0])), xDir=tuple(u), normal=tuple(t))).polyline([(0,0),(DOCK_TAB_OUT - 3,0),(0,12)]).close().extrude(3, both=True)   # plane y = -Z
    return b.union(tab).union(g)
def dock_edge(tower="A"):
    u = vec(TOWER_ANG[tower]); return u*(CC_NOSE_D + SKIRT_D - 1.0 + DOCK_TAB_OUT), DOCK_Z0
