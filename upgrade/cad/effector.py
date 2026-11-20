"""E3D V6 effector (groove mount, 7 mm plate), clamp with heatsink-fan mount + cable anchor,
fan/blower shroud, and a removable clip-on microswitch Z probe with a parking dock."""
import numpy as np, cadquery as cq
from params import *
from common import *

Z_GROOVE0 = 1.0                         # groove section in the plate z 1..7 (lower collar in a 1 mm counterbore)
Z_MOUNT_TOP = Z_GROOVE0 + V6_GROOVE[1] + V6_TOP_COLLAR[1]   # 10.7
Z_TIP = Z_MOUNT_TOP - V6_TOTAL                              # nozzle tip, effector coords (plate bottom = 0)
EDGE_R = 27.0                            # flat plate edge distance between joint blocks

def plate():
    # triangle-ish plate: hexagon with flats at edge directions, blocks at tower directions
    p = cq.Workplane("XY").polygon(6, 2*EDGE_R/np.cos(np.radians(30))).extrude(EFF_T)   # flats at 30/90/.../270
    for a in (90, 210, 330):
        u = vec(a); t = np.cross([0,0,1.0], u)
        pl = cq.Plane(origin=tuple(u*EFF_JOINT_R + np.array([0,0,EFF_BLOCK/2])), xDir=tuple(t), normal=(0,0,1))
        blk = cq.Workplane(pl).rect(EFF_JOINT_SP - 10, EFF_BLOCK).extrude(EFF_BLOCK/2, both=True)
        web = cq.Workplane("XY").polyline([tuple((u*EFF_JOINT_R + t*(EFF_JOINT_SP/2-5))[:2]), tuple((u*EFF_JOINT_R - t*(EFF_JOINT_SP/2-5))[:2]), (0,0)]).close().extrude(EFF_T)
        p = p.union(blk).union(web)
        hole = cq.Workplane(cq.Plane(origin=tuple(u*EFF_JOINT_R - t*30 + np.array([0,0,EFF_BLOCK/2])), xDir=tuple(u), normal=tuple(t))).circle(1.45).extrude(60)
        p = p.cut(hole)   # M3 tap for ball studs, both ends
    # V6 groove mount: groove bore 12.2 with insertion slot towards +X (heater-lead side), lower collar counterbore
    p = p.cut(cq.Workplane("XY").workplane(offset=-1).circle(V6_GROOVE[0]/2 + 0.15).extrude(EFF_T + 2))
    p = p.cut(cq.Workplane("XY").workplane(offset=-1).center(15, 0).rect(30, V6_GROOVE[0] + 0.3).extrude(EFF_T + 2))
    p = p.cut(cq.Workplane("XY").workplane(offset=-1).circle(V6_LOW_COLLAR[0]/2 + 0.2).extrude(1 + Z_GROOVE0))
    p = p.cut(cq.Workplane("XY").workplane(offset=-1).center(15, 0).rect(30, V6_LOW_COLLAR[0] + 0.4).extrude(1 + Z_GROOVE0))
    # clamp screws (M3, heat-set inserts) and shroud screws
    for xy in [(-12, 12), (-12, -12), (22, 12), (22, -12)]:
        p = p.cut(cq.Workplane("XY").workplane(offset=-1).center(*xy).circle(2.0).extrude(EFF_T + 2))   # M3 insert 4.0
    # cable/filament pass-through for heater+thermistor leads (rear)
    return p

def clamp():
    """groove clamp: fills the insertion slot (tongue), presses the top collar; carries the
    cable anchor post (M3x50 stand-off) - consolidates clamp + cable anchor."""
    c = cq.Workplane("XY").workplane(offset=EFF_T).center(5, 0).rect(42, 34).extrude(5).edges("|Z").fillet(4)
    tongue = cq.Workplane("XY").workplane(offset=Z_GROOVE0 + 0.1).center(15.5, 0).rect(29, V6_GROOVE[0] - 0.1).extrude(EFF_T - Z_GROOVE0 - 0.1)
    tongue = tongue.cut(cq.Workplane("XY").workplane(offset=0).circle(V6_GROOVE[0]/2).extrude(EFF_T + 1))
    c = c.union(tongue)
    c = c.cut(cq.Workplane("XY").workplane(offset=EFF_T - 0.1).circle(V6_TOP_COLLAR[0]/2 + 0.15).extrude(V6_TOP_COLLAR[1] + 0.1 - 0.3))  # 0.3 squeeze on the top collar
    c = c.cut(cq.Workplane("XY").workplane(offset=EFF_T).circle(4.5).extrude(10))                    # bowden coupling
    for xy in [(-12, 12), (-12, -12), (22, 12), (22, -12)]:
        c = c.cut(cq.Workplane("XY").workplane(offset=EFF_T - 1).center(*xy).circle(1.7).extrude(8))
        c = c.cut(cq.Workplane("XY").workplane(offset=EFF_T + 3).center(*xy).circle(3.0).extrude(4))
    for a in (90, 210, 330):
        u = vec(a); t = np.cross([0,0,1.0], u)
        pl = cq.Plane(origin=tuple(u*EFF_JOINT_R), xDir=tuple(t), normal=(0,0,1))
        c = c.cut(cq.Workplane(pl).rect(EFF_JOINT_SP + 12, EFF_BLOCK + 2*CLR_FIT + 4).extrude(30))
    post = cq.Workplane("XY").workplane(offset=EFF_T + 5).center(-14, 0).circle(4).extrude(12).faces(">Z").workplane().hole(2.5, 12)
    c = c.union(post)
    return c

def v6():
    """E3D V6 envelope (with silicone sock) for checks/assembly."""
    z = Z_GROOVE0
    parts = [cq.Workplane("XY").workplane(offset=z - V6_LOW_COLLAR[1]).circle(V6_LOW_COLLAR[0]/2).extrude(V6_LOW_COLLAR[1]),
             cq.Workplane("XY").workplane(offset=z).circle(V6_GROOVE[0]/2).extrude(V6_GROOVE[1]),
             cq.Workplane("XY").workplane(offset=z + V6_GROOVE[1]).circle(V6_TOP_COLLAR[0]/2).extrude(V6_TOP_COLLAR[1]),
             cq.Workplane("XY").workplane(offset=z - V6_LOW_COLLAR[1] - V6_SINK_L).circle(V6_SINK_D/2).extrude(V6_SINK_L),
             cq.Workplane("XY").workplane(offset=Z_TIP + 5.0 + V6_BLOCK[2] - 0.01).circle(3.0).extrude(z - V6_LOW_COLLAR[1] - V6_SINK_L - (Z_TIP + 5 + V6_BLOCK[2]) + 0.02)]
    v = parts[0]
    for q in parts[1:]: v = v.union(q)
    return v, heater_block(), nozzle()

def heater_block(sock=True):
    s = V6_SOCK if sock else 0
    return cq.Workplane("XY").workplane(offset=Z_TIP + 5.0 - s).center(V6_BLOCK_OFF, 0).rect(V6_BLOCK[0] + 2*s, V6_BLOCK[1] + 2*s).extrude(V6_BLOCK[2] + 2*s)

def nozzle():
    return cq.Workplane("XY").workplane(offset=Z_TIP).circle(0.5).workplane(offset=5.0).circle(3.5).loft()

def shroud():
    """heatsink duct with 30x30 fan on the rear (+Y) and a 4010 blower pad on -X, screwed under the plate."""
    zt = 0.0; zb = Z_GROOVE0 - V6_LOW_COLLAR[1] - V6_SINK_L - 1.0
    s = cq.Workplane("XY").workplane(offset=zb).center(0, 3).rect(32, 32).extrude(zt - zb)
    s = s.cut(cq.Workplane("XY").workplane(offset=zb - 1).circle(V6_SINK_D/2 + 0.6).extrude(zt - zb + 2))
    s = s.cut(cq.Workplane("XY").workplane(offset=zb - 1).center(15, 0).rect(30, V6_SINK_D + 1.2).extrude(zt - zb + 2))   # front-load slot (+X)
    # rear fan face at y = 19 (30x30 fan, 24 mm hole pattern, 2.8 self-tappers)
    pl = cq.Plane(origin=(0, 19, (zb + zt)/2), xDir=(1,0,0), normal=(0,1,0))
    s = s.cut(cq.Workplane(pl).workplane(offset=-6).circle(13.5).extrude(8))
    for dx in (-12, 12):
        for dz in (-12, 12):
            s = s.cut(cq.Workplane(pl).workplane(offset=-8).center(dx, dz).circle(1.2).extrude(10))
    # blower pad on -X side with outlet duct pointing at the nozzle tip
    pad = cq.Workplane("XY").workplane(offset=zb).center(-19, 3).rect(6, 32).extrude(zt - zb)
    s = s.union(pad)
    duct_pts = [(-23, zb + 2), (-23, Z_TIP + 6.0), (-13, Z_TIP + 0.8), (-13, Z_TIP + 3.6), (-17, Z_TIP + 8.0), (-17, zb + 2)]
    duct = cq.Workplane("XZ").polyline(duct_pts).close().extrude(7.5, both=True).translate((0, -2, 0))
    s = s.union(duct)
    # plate screws (to inserts in the plate) - lugs
    for xy in [(-12, 12), (-12, -12)]:
        lug = cq.Workplane("XY").workplane(offset=zt - 6).center(*xy).circle(4).extrude(6).faces(">Z").workplane().hole(3.4, 6)
        s = s.union(lug)
        s = s.cut(cq.Workplane("XY").workplane(offset=zt - 6.1).center(*xy).circle(1.7).extrude(6.2))
    return s

# ---------- probe ----------
def probe_frame():
    """local probe frame: origin at plate edge midpoint, x tangential, y outward, z up (plate bottom z=0)."""
    u = vec(PROBE_SIDE_ANG); t = np.cross([0,0,1.0], u)
    return u, t

def switch_body(trigger_z):
    """switch model: lever down, trigger point at trigger_z (effector coords)."""
    u, t = probe_frame(); yb = EDGE_R + 10.0
    bot = trigger_z + SW_LEVER_DROP
    pl = cq.Plane(origin=tuple(u*(yb + SW_T/2) + np.array([0,0,bot])), xDir=tuple(t), normal=tuple(u))
    body = cq.Workplane(pl).center(0, SW_H/2).rect(SW_L, SW_H).extrude(SW_T/2, both=True)
    lever = cq.Workplane(pl).center(-2, -SW_LEVER_DROP/2).rect(12, SW_LEVER_DROP).extrude(2, both=True)
    return body.union(lever)

def probe_bracket(adj=0.0):
    """clip-on bracket: 7.5 mm slot over the plate edge, M3 clamp screw + nut trap, vertical arm with two
    vertical slots (+-2.5 mm) for the switch screws (M2.5). adj = slot position used for the nominal assembly."""
    u, t = probe_frame()
    # clip block around the plate edge - built in a local frame (y = outward), then rotated
    rot = PROBE_SIDE_ANG - 90.0
    loc = cq.Workplane("XY").workplane(offset=-3).center(0, EDGE_R + 4).rect(PROBE_CLIP_W, 14).extrude(EFF_T + 6)
    loc = loc.cut(cq.Workplane("XY").workplane(offset=-0.25).center(0, EDGE_R - 7).rect(PROBE_CLIP_W + 2, 16).extrude(EFF_T + 0.5))  # grips 4 mm of plate
    loc = loc.cut(cq.Workplane("XY").workplane(offset=-4).center(0, EDGE_R + 6).circle(1.7).extrude(20))
    loc = loc.cut(cq.Workplane("XY").workplane(offset=-3.1).center(0, EDGE_R + 6).polygon(6, 6.4).extrude(2.6))
    clip = loc.rotate((0,0,0), (0,0,1), rot)
    # vertical arm down to the switch, outside face at yb
    yb = EDGE_R + 10.0
    trig = Z_TIP - PROBE_DEPLOY
    bot = trig + SW_LEVER_DROP
    zb = bot + SW_H - 3.0
    z_neck = -4.0
    arm = cq.Workplane(cq.Plane(origin=tuple(u*(yb - 4.0) + np.array([0,0,(zb - 3 + z_neck)/2])), xDir=tuple(t), normal=tuple(u))).rect(PROBE_ARM_W, z_neck - zb + 3).extrude(4.0, both=True)
    neck = cq.Workplane(cq.Plane(origin=tuple(u*(yb - 4.0) + np.array([0,0,(z_neck - 1 + 4.5)/2])), xDir=tuple(t), normal=tuple(u))).rect(PROBE_CLIP_W, 4.5 - z_neck + 1).extrude(4.0, both=True)
    arm = arm.union(neck)
    br = clip.union(arm)
    # switch screw slots (vertical, +-2.5)
    for dx in (-SW_HOLE_SP/2, SW_HOLE_SP/2):
        hz = bot + SW_H - SW_HOLE_Y + adj
        c = t*dx + u*(yb - 10)
        sl = cq.Workplane(cq.Plane(origin=tuple(c + np.array([0,0,hz])), xDir=tuple(t), normal=tuple(u))).slot2D(5.0 + 2.6, 2.6, angle=90).extrude(20)
        br = br.cut(sl)
    return br

def dock_tab():
    """parking tab for the stowed probe: a 7 mm 'effector edge' that bolts to the corner cover nose."""
    t = cq.Workplane("XY").rect(30, 16).extrude(EFF_T)
    t = t.union(cq.Workplane("XY").center(0, -10).rect(30, 6).extrude(24))       # back plate on the nose face
    for dx in (-9, 9):
        t = t.cut(cq.Workplane("XZ").workplane(offset=8).center(dx, 16).circle(1.7).extrude(10))
    return t

if __name__ == "__main__":
    for nm, wp in [("effector", plate()), ("eff_clamp", clamp()), ("eff_shroud", shroud()), ("probe_bracket", probe_bracket()), ("probe_dock", dock_tab())]:
        bb = wp.val().BoundingBox(); print(nm, round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), wp.val().isValid())
    print("nozzle tip z", Z_TIP, "trigger z", Z_TIP - PROBE_DEPLOY)
