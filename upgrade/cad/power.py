"""PSU straps (frame-mounted, under the base), terminal cover, IEC inlet bracket, golf-foot riser."""
import numpy as np, cadquery as cq
from params import *
from common import *

RAIL_SLOT_D = RAIL_OUTER_D - EXTR/2        # 114: bottom slot centre line of the lower horizontals
SIDE_N = {"AB": vec(270), "BC": vec(30), "CA": vec(150)}
def _psu_frame(wp):
    """geometry modelled with the PSU long axis on X (terminals +X) -> rotate to long axis +Y, translate."""
    return wp.rotate((0,0,0), (0,0,1), 90).translate((PSU_CENTER[0], PSU_CENTER[1], 0))
def psu_box():
    zt = -STRAP_T
    return _psu_frame(cq.Workplane("XY").workplane(offset=zt - PSU_H).rect(PSU_L, PSU_W).extrude(PSU_H))

def strap_ends(y):
    xa = (RAIL_SLOT_D - 0.5*y)/0.866
    return -xa, xa

def strap_half(k, side):
    """k = strap index, side -1 (CA end) / +1 (BC end). Lap joint at x=0 (upper/lower half-thickness)."""
    y = STRAP_Y[k]; xa = strap_ends(y)[1]
    x0, x1 = (0.0, xa + 8) if side > 0 else (-(xa + 8), 0.0)
    s = cq.Workplane("XY").workplane(offset=-STRAP_T).center((x0 + x1)/2, y).rect(x1 - x0, STRAP_W).extrude(STRAP_T)
    # end pad on the rail (rotated parallel to the rail), 2x M4 T-nut
    n = SIDE_N["BC"] if side > 0 else SIDE_N["CA"]; t = np.cross([0,0,1.0], n)
    pc = n*RAIL_SLOT_D + t*np.dot(np.array([side*xa, y, 0]) - n*RAIL_SLOT_D, t)
    pad = cq.Workplane(cq.Plane(origin=tuple(pc - np.array([0,0,STRAP_T])), xDir=tuple(t), normal=(0,0,1))).rect(46, EXTR - 1).extrude(STRAP_T)
    s = s.union(pad)
    for d in (-15, 15):
        p = pc + t*d
        s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(p[0], p[1]).circle(2.25).extrude(STRAP_T + 2))
        s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(p[0], p[1]).circle(4.3).extrude(4.5))
    # keep the pad inside the rail footprint (do not show past the outer face)
    keep = cq.Workplane(cq.Plane(origin=tuple(n*(RAIL_OUTER_D - 0.5) - np.array([0,0,50])), xDir=tuple(t), normal=tuple(-n))).rect(600, 200).extrude(600)
    s = s.intersect(keep)
    # lap joint: BC half keeps the lower half over x<30, CA half the upper half
    lap = 30.0
    if side > 0:
        s = s.union(cq.Workplane("XY").workplane(offset=-STRAP_T).center(-lap/2, y).rect(lap, STRAP_W).extrude(STRAP_T/2))
        s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T/2).center(lap/2, y).rect(lap + 0.01, STRAP_W + 2).extrude(STRAP_T))
    else:
        s = s.union(cq.Workplane("XY").workplane(offset=-STRAP_T/2).center(lap/2, y).rect(lap, STRAP_W).extrude(STRAP_T/2))
        s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(-lap/2, y).rect(lap + 0.01, STRAP_W + 2).extrude(STRAP_T/2 + 1))
    for xb in (-lap/2 + 7, lap/2 - 7):  # 2x M4 bolt + nut through the lap
        s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(xb, y).circle(2.25).extrude(STRAP_T + 2))
    # PSU base screws: long slots (unknown hole pattern) +-30 around x = +-PSU_L/2 - 30 (well clear of lap)
    xs = side*30.0      # PSU base screws (if your PSU base holes land on this strap): slot x 15..45
    s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(xs, y).slot2D(30 + 4.5, 4.5).extrude(STRAP_T + 2))
    s = s.cut(cq.Workplane("XY").workplane(offset=-4.0).center(xs, y).slot2D(30 + 9, 9).extrude(5))
    # M3 heat-set inserts for the side clips (strap 0) / terminal cover lugs (strap 1)
    xt = side*(PSU_W/2 + 0.6 + 7.0)
    s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(xt, y).circle(2.0).extrude(6))
    # zip-tie slots for the cable guide (DC leads up to the board)
    s = s.cut(cq.Workplane("XY").workplane(offset=-STRAP_T - 1).center(side*(xa - 30), y).rect(4, STRAP_W - 8).extrude(STRAP_T + 2))
    return s

def psu_clip(side):
    """L-clip on strap 0: holds the PSU long side with an M4 into the PSU side hole (vertical slot +-6
    because the hole height varies), M3 up into the strap insert."""
    y = STRAP_Y[0]; x0 = side*(PSU_W/2 + 0.6); zt = -STRAP_T
    tab = cq.Workplane("XY").workplane(offset=zt - 4).center(side*(PSU_W/2 + 0.6 + 7.0), y).rect(14, 18).extrude(4)
    leg = cq.Workplane("XY").workplane(offset=zt - 34).center(x0 + side*1.5, y).rect(3, 18).extrude(34)
    c = tab.union(leg)
    c = c.cut(cq.Workplane("XY").workplane(offset=zt - 6).center(side*(PSU_W/2 + 0.6 + 7.0), y).circle(1.7).extrude(8))
    c = c.cut(cq.Workplane("YZ").workplane(offset=x0 - 3).center(y, zt - 22).slot2D(12 + 4.5, 4.5, angle=90).extrude(6))
    return c

def terminal_cover():
    """insulating 5-sided cap over the PSU terminal end (towards tower C), open towards the PSU body and
    the straps. Side-wall lugs screw up into strap 1 (2x M3 inserts); the side walls carry vertical M4 slots
    into the PSU side holes, so the cap is also the rear PSU retainer. Mains (L/N/PE) enter through a grommet
    slot on the B-C side (towards the inlet), DC leaves on the C-A side. Unscrew the cap for access to the PE
    terminal (bond PE to the frame too: ring lug under a strap T-nut screw)."""
    xe = PSU_L/2; zt = -STRAP_T; zb = zt - PSU_H
    c, w = 0.6, 2.2
    x0, x1 = xe - 30.0, xe + 14.0
    outer = cq.Workplane("XY").workplane(offset=zb - c - w).center((x0 + x1 + w)/2, 0).rect(x1 - x0 + w, PSU_W + 2*(c + w)).extrude(zt - (zb - c - w))
    inner = cq.Workplane("XY").workplane(offset=zb - c).center((x0 - 5 + x1)/2, 0).rect(x1 - x0 + 5, PSU_W + 2*c).extrude(PSU_H + 5)
    hood = outer.cut(inner)
    ys = STRAP_Y[1] - PSU_CENTER[1]          # strap 1 in PSU-local x
    for sy in (-1, 1):
        lug = cq.Workplane("XY").workplane(offset=zt - 4).center(ys, sy*(PSU_W/2 + c + 5.5)).rect(16, 11).extrude(4)
        hood = hood.union(lug)
        hood = hood.cut(cq.Workplane("XY").workplane(offset=zt - 6).center(ys, sy*(PSU_W/2 + 0.6 + 7.0)).circle(1.7).extrude(8))
        hood = hood.cut(cq.Workplane("XZ").workplane(offset=-(sy*(PSU_W/2 + c + w/2)) - 3).center(xe - 15, zt - 22).slot2D(12 + 4.5, 4.5, angle=90).extrude(6))
    for sy in (1, -1):      # +y local -> -X global after rotation = C-A side ... (mains towards B-C = local -y)
        yy = sy*(PSU_W/2 + c + w/2)
        hood = hood.cut(cq.Workplane("XZ").workplane(offset=-yy - 3).center(xe + 3, zt - 16).slot2D(16, 9).extrude(6))
    return _psu_frame(hood)

def strap_pad(k=1, side=1):
    """centre of the rail pad of a strap end (on the rail bottom-slot line) and the rail direction."""
    y = STRAP_Y[k]; xa = strap_ends(y)[1]
    n = SIDE_N["BC"] if side > 0 else SIDE_N["CA"]; t = np.cross([0,0,1.0], n)
    pc = n*RAIL_SLOT_D + t*np.dot(np.array([side*xa, y, 0]) - n*RAIL_SLOT_D, t)
    return pc, n, t

INLET_W = INLET_FLANGE[0] + 16; INLET_H = INLET_FLANGE[1] + 14
INLET_SHIFT = -14.0    # bracket centre offset from the strap pad, towards B (clears the terminal cover)
def _inlet_geo():
    pc, n, t = strap_pad(1, 1)
    zt = -STRAP_T                       # top plate sits under the strap pad, same 2 screws
    s0 = RAIL_SLOT_D - 9.5; s1 = RAIL_OUTER_D + SKIRT_D
    return pc, n, t, zt, s0, s1

def inlet_bracket(fuse=False):
    """separate inlet bracket: top plate under the strap-2 (B-C) rail pad, held by the same two M4 T-nut
    screws (use M4x20); vertical face plate flush with the skirt front plane, under the skirt.
    One cutout for the combined IEC C14 + fuse + switch module (screw flange)."""
    pc, n, t, zt, s0, s1 = _inlet_geo(); W, H = INLET_W, INLET_H
    alongc = np.dot(pc, t) + INLET_SHIFT
    top = cq.Workplane(cq.Plane(origin=tuple(n*((s0 + s1)/2) + t*alongc + np.array([0,0,zt - 5 + (0.2 if fuse else 0)])), xDir=tuple(t), normal=(0,0,1))).rect(W, s1 - s0).extrude(5)
    fp_c = n*(s1 - 1.5) + t*alongc
    face = cq.Workplane(cq.Plane(origin=tuple(fp_c + np.array([0,0,zt - H/2])), xDir=tuple(t), normal=tuple(n))).rect(W, H).extrude(3.0).translate(tuple(-n*1.5))
    b = top.union(face)
    for s_ in (-1, 1):   # side gussets (plane y = -Z)
        g = cq.Workplane(cq.Plane(origin=tuple(n*s0 + t*(alongc + s_*(W/2 - 1.5))), xDir=tuple(n), normal=tuple(t))).polyline([(0, -zt), (s1 - s0 - 3, -zt), (s1 - s0 - 3, -(zt - H + 2)), (0, -(zt - 5))]).close().extrude(1.5, both=True)
        b = b.union(g)
    pl = cq.Plane(origin=tuple(fp_c + np.array([0,0,zt - H/2])), xDir=tuple(t), normal=tuple(n))
    b = b.cut(cq.Workplane(pl).workplane(offset=-5).rect(*INLET_CUT).extrude(12))
    for dx in (-INLET_HOLE_SP/2, INLET_HOLE_SP/2):
        b = b.cut(cq.Workplane(pl).workplane(offset=-5).center(dx, 0).circle(1.7).extrude(12))
    for d in (-15, 15):   # the strap pad's T-nut screws pass through
        p = pc + t*d
        b = b.cut(cq.Workplane("XY").workplane(offset=zt - 7).center(p[0], p[1]).circle(2.25).extrude(10))
    # strain relief: zip-tie bar with a window along the bar
    bar_c = n*(s0 + 3.5) + t*(alongc - W/2 + 12)
    bar = cq.Workplane(cq.Plane(origin=tuple(bar_c + np.array([0,0,zt - 5])), xDir=tuple(t), normal=(0,0,1))).rect(14, 6).extrude(-8)
    bar = bar.cut(cq.Workplane(cq.Plane(origin=tuple(bar_c + np.array([0,0,zt - 9.5])), xDir=tuple(n), normal=tuple(t))).rect(3.5, 3.0).extrude(10, both=True))
    return b.union(bar)

def strap_inlet_combined():
    """consolidated alternative: strap 2 (B-C half) and the inlet bracket as one print."""
    return strap_half(1, 1).union(inlet_bracket(fuse=False).translate((0, 0, 0.01)))

def inlet_module():
    pc, n, t, zt, s0, s1 = _inlet_geo(); fp_c = n*(s1 - 1.5) + t*(np.dot(pc, t) + INLET_SHIFT)
    H = INLET_H; zc = zt - H/2
    pl = cq.Plane(origin=tuple(fp_c + np.array([0,0,zc])), xDir=tuple(t), normal=tuple(n))
    fl = cq.Workplane(pl).workplane(offset=1.5).rect(*INLET_FLANGE).extrude(3)
    body = cq.Workplane(pl).workplane(offset=1.5).rect(INLET_CUT[0] - 0.5, INLET_CUT[1] - 0.5).extrude(-INLET_BODY_DEPTH)
    plug = cq.Workplane(pl).workplane(offset=4.5).rect(40, 30).extrude(45)      # mains plug + bend envelope
    return fl.union(body), plug

def foot_outline():
    """plate outline of the printed golf foot (v2), holes at (+-38.85, 0)."""
    import trimesh, shapely.geometry as sg
    from refs import FOOT_STL
    m = trimesh.load(FOOT_STL); sec = m.section([0,0,1], [0,0,2.5])
    polys = [sg.Polygon(e[:, :2]) for e in sec.discrete]; outer = max(polys, key=lambda p: p.area)
    outer = sg.Polygon(outer.exterior).simplify(0.2)
    cx = (37.3 - 40.4)/2
    return [(x - cx, y - 44.3) for x, y in list(outer.exterior.coords)[:-1]]

def golf_riser():
    """riser between the corner underside and the golf-ball foot plate (same outline/holes as the foot).
    Use M4 screws 22 mm longer than the original foot screws."""
    r = cq.Workplane("XY").polyline(foot_outline()).close().extrude(GOLF_RISER)
    for x in (-FOOT_HOLE_SPAN/2, FOOT_HOLE_SPAN/2):
        r = r.cut(cq.Workplane("XY").workplane(offset=-1).center(x, 0).circle(2.25).extrude(GOLF_RISER + 2))
    r = r.cut(cq.Workplane("XY").workplane(offset=-1).center(0, -19).circle(14).extrude(GOLF_RISER + 2))   # material saver
    return r

if __name__ == "__main__":
    for nm, wp in [("psu_strap_1_CA", strap_half(0, -1)), ("psu_strap_1_BC", strap_half(0, 1)), ("psu_strap_2_CA", strap_half(1, -1)), ("psu_strap_2_BC", strap_half(1, 1)),
                   ("psu_term_cover", terminal_cover()), ("psu_clip", psu_clip(1)), ("inlet_bracket", inlet_bracket()), ("golf_riser", golf_riser())]:
        bb = wp.val().BoundingBox(); print(nm, round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), wp.val().isValid())
    print("floor z with riser", -(GOLF_RISER + FOOT_BALL_SEAT + FOOT_BALL_D), "PSU bottom", -STRAP_T - PSU_H)
