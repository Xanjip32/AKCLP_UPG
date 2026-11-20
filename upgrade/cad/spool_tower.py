"""Top V2: central upright with three spool arms (one per tower), carried into the top
horizontals by a 3-spoke spider (2x M4 T-nut per spoke into the top-rail slot at the fascia joint).
Each arm is an M8 rod clamped in a printed arm root; spool rides on two bearing cones (608) and is
held by a removable knob retainer, so each spool changes individually."""
import numpy as np, cadquery as cq
from params import *
from common import *

Z_RAIL_TOP = VERT_TOP_Z                       # 682 top face of top horizontals
R_RAIL_C   = RAIL_OUTER_D - EXTR/2            # 114 rail centre line distance
HUB_R      = 52.0
HUB_BOLT_R = (41.5, 48.5)
def axle_z():
    return TOP_Z0 + TOP_H + AXLE_CLEAR + SPOOL_D/2      # spool rim clears caps/fascia
POST_Z0 = Z_RAIL_TOP + SPIDER_H
def post_h(): return axle_z() - POST_Z0 + 12.0

def spoke(side_ang):
    """spoke from the hub to the rail top face, foot straddles the fascia joint."""
    n = vec(side_ang); t = np.cross([0,0,1.0], n)
    r_out = RAIL_OUTER_D - CLR_FIT                 # stay inside the rail outer face (fascia lip outside it)
    L = r_out - (HUB_R - 14)
    pl = cq.Plane(origin=tuple(n*((r_out + HUB_R - 14)/2) + np.array([0,0,Z_RAIL_TOP])), xDir=tuple(t), normal=(0,0,1))
    beam = cq.Workplane(pl).rect(22, L).extrude(SPIDER_H)
    foot = cq.Workplane(pl).center(0, -(L/2 - 12)).rect(46, 24).extrude(8)
    s = beam.union(foot).edges("|Z").fillet(2.0)
    # 2x M4 through the foot into T-nuts in the rail top slot (slot on rail centre line)
    for k in (-14, 14):
        p = n*R_RAIL_C + t*k
        s = s.cut(cq.Workplane("XY").workplane(offset=Z_RAIL_TOP - 1).center(p[0], p[1]).circle(2.25).extrude(20))
        s = s.cut(cq.Workplane("XY").workplane(offset=Z_RAIL_TOP + 8).center(p[0], p[1]).circle(4.3).extrude(20))
    # half-lap over the hub floor: lower 8 mm removed inside the hub, 2x M5 down into hub inserts
    lap = cq.Workplane(cq.Plane(origin=tuple(n*((HUB_R - 14 + HUB_R + 1)/2) + np.array([0,0,Z_RAIL_TOP - 1])), xDir=tuple(t), normal=(0,0,1))).rect(30, 15 + 0.01).extrude(9)
    s = s.cut(lap)
    for k in HUB_BOLT_R:
        p = n*k
        s = s.cut(cq.Workplane("XY").workplane(offset=Z_RAIL_TOP - 1).center(p[0], p[1]).circle(2.75).extrude(30))
    # filament guide eyelet on the spoke (PTFE 4 mm OD) for V2 routing
    return s

def hub():
    h = cq.Workplane("XY").workplane(offset=Z_RAIL_TOP).polygon(6, 2*HUB_R).extrude(SPIDER_H)
    h = h.edges("|Z").fillet(4)
    # spoke sockets: recess 22 wide so spokes key in, depth 8
    for a in (270, 30, 150):
        n = vec(a)
        sock = cq.Workplane(cq.Plane(origin=tuple(n*(HUB_R - 14 + 15) + np.array([0,0,Z_RAIL_TOP + 8])), xDir=tuple(n), normal=(0,0,1))).rect(30 + 0.1, 22 + 2*CLR_FIT).extrude(SPIDER_H)
        h = h.cut(sock)
        for k in HUB_BOLT_R:     # M5 heat-set inserts (6.4 mm hole) in the 8 mm hub floor
            p = n*k
            h = h.cut(cq.Workplane("XY").workplane(offset=Z_RAIL_TOP + 0.8).center(p[0], p[1]).circle(3.2).extrude(30))
    for k in range(3):   # M5 inserts for the post flange screws
        q = vec(60 + 120*k)*(HUB_R - 13)
        h = h.cut(cq.Workplane("XY").workplane(offset=Z_RAIL_TOP + 4).center(q[0], q[1]).circle(3.2).extrude(SPIDER_H))
    return h

def spider_ring():
    """hub + spokes are separate prints; this joins them for checks."""
    s = hub()
    for a in (270, 30, 150): s = s.union(spoke(a))
    return s

def post():
    H = post_h()
    p = cq.Workplane("XY").workplane(offset=POST_Z0).polygon(6, POST_OD).extrude(H)
    p = p.faces(">Z").workplane().polygon(6, POST_OD - 8).cutBlind(-(H - 6))
    flange = cq.Workplane("XY").workplane(offset=POST_Z0).polygon(6, 2*HUB_R - 10).extrude(6)
    p = p.union(flange)
    for k in range(3):   # 3x M5 flange screws into the hub (inserts)
        q = vec(60 + 120*k)*(HUB_R - 13)
        p = p.cut(cq.Workplane("XY").workplane(offset=POST_Z0 - 1).center(q[0], q[1]).circle(2.75).extrude(10))
    for tw in "ABC":
        u = vec(TOWER_ANG[tw]); z = axle_z()
        for dz in (-9.0, 9.0):
            p = p.cut(cq.Workplane(cq.Plane(origin=tuple(u*5 + np.array([0,0,z+dz])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))).circle(2.75).extrude(30))
    return p

def arm_root(tower):
    """bolts onto the post head (2x M5), clamps the M8 rod pointing at the tower."""
    u = vec(TOWER_ANG[tower]); z = axle_z()
    pl = cq.Plane(origin=tuple(u*(POST_OD/2 + 20) + np.array([0,0,z])), xDir=tuple(u), normal=tuple(np.cross(u,[0,0,1.0])))
    blk = cq.Workplane(pl).rect(44, 28).extrude(11, both=True)
    rod = cq.Workplane(cq.Plane(origin=tuple(u*(POST_OD/2 - 2) + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))).circle(ROD_D/2 + 0.2).extrude(60)
    nut = cq.Workplane(cq.Plane(origin=tuple(u*(POST_OD/2 + 6) + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))).polygon(6, 15.0).extrude(7)
    blk = blk.cut(rod).cut(nut)
    for dz in (-9.0, 9.0):   # 2x M5 x 50 through the root into nuts inside the post
        b = cq.Workplane(cq.Plane(origin=tuple(u*(POST_OD/2 - 6) + np.array([0,0,z+dz])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))).circle(2.75).extrude(60)
        blk = blk.cut(b)
    return blk

def spacer(tower):
    u = vec(TOWER_ANG[tower]); z = axle_z(); r0 = POST_OD/2 + 42
    pl = cq.Plane(origin=tuple(u*r0 + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))
    return cq.Workplane(pl).circle(9).circle(ROD_D/2 + 0.3).extrude(SPOOL_R_IN - r0 - 8)

def cone(tower, inner=True):
    """bearing cone: centres spool bores 38-80 mm, 608 bearing inside (22x7)."""
    u = vec(TOWER_ANG[tower]); z = axle_z()
    r0 = SPOOL_R_IN - 8 if inner else SPOOL_R_IN + SPOOL_W + 8
    d = 1 if inner else -1
    pl = cq.Plane(origin=tuple(u*r0 + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u*d))
    c = cq.Workplane(pl).circle(44).extrude(3).union(cq.Workplane(pl).workplane(offset=3).circle(40).workplane(offset=18).circle(16).loft())
    c = c.cut(cq.Workplane(pl).circle(11.05).extrude(7.2)).cut(cq.Workplane(pl).circle(ROD_D/2 + 1).extrude(30))
    return c

def knob(tower):
    u = vec(TOWER_ANG[tower]); z = axle_z(); r0 = SPOOL_R_IN + SPOOL_W + 8
    pl = cq.Plane(origin=tuple(u*r0 + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))
    k = cq.Workplane(pl).polygon(8, 40).extrude(14)
    k = k.cut(cq.Workplane(pl).circle(ROD_D/2 + 0.2).extrude(20)).cut(cq.Workplane(pl).workplane(offset=6).polygon(6, 15.0).extrude(6.6))
    return k

def spool(tower):
    u = vec(TOWER_ANG[tower]); z = axle_z()
    pl = cq.Plane(origin=tuple(u*SPOOL_R_IN + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))
    return cq.Workplane(pl).circle(SPOOL_D/2).circle(SPOOL_BORE/2).extrude(SPOOL_W)

def rod(tower):
    u = vec(TOWER_ANG[tower]); z = axle_z(); r0 = POST_OD/2 + 1; r1 = SPOOL_R_IN + SPOOL_W + 8 + 14
    pl = cq.Plane(origin=tuple(u*r0 + np.array([0,0,z])), xDir=tuple(np.cross(u,[0,0,1.0])), normal=tuple(u))
    return cq.Workplane(pl).circle(ROD_D/2).extrude(r1 - r0), (r1 - r0)

def loads():
    g = 9.81; W = SPOOL_MAX_KG*g
    lever = SPOOL_R_IN + SPOOL_W/2 - (POST_OD/2 + 42)            # spool centre to arm-root face (clamp exit)
    M = W*lever/1000.0                                            # N*m at the rod root
    d3 = ROD_D*0.809                                              # M8 core ~6.47
    sig = M*1000/(np.pi*d3**3/32)
    # one spool alone: moment about the post foot -> spider spokes -> rail T-nuts
    r_cg = SPOOL_R_IN + SPOOL_W/2
    M_hub = W*r_cg/1000.0
    F_bolt = M_hub*1000/(2*R_RAIL_C*np.cos(np.radians(60)))/2     # worst spoke pair, 2 bolts per foot
    return dict(spool_weight_N=round(W,1), rod_lever_mm=round(lever,1), rod_moment_Nm=round(M,2), rod_stress_MPa=round(sig,1),
                hub_moment_one_spool_Nm=round(M_hub,2), tnut_force_est_N=round(F_bolt,1), axle_z=round(axle_z(),1), post_h=round(post_h(),1))

if __name__ == "__main__":
    print(loads())
    for nm, wp in [("spider_hub", hub()), ("spider_spoke", spoke(270)), ("post", post()), ("arm_root", arm_root("C")), ("spacer", spacer("C")), ("cone", cone("C")), ("knob", knob("C"))]:
        bb = wp.val().BoundingBox(); print(nm, round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), wp.val().isValid())
