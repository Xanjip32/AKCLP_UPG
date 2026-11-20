"""Reference (existing) geometry placed in printer coordinates, as trimesh meshes."""
import numpy as np, trimesh, os
from params import *
from common import vec, side_normals
U = "/mnt/user-data/uploads/DV_AKLP"
W = U + "/.workrefs"
FRAME_STL = W + "/Anycubic Kossel Linear Plus Frame CAD Model - 2965780/files/anycubic_kossel_linear_plus.stl"
SKIRT = {k: U + f"/STLs/Skirts_Bottom/dv_bottom_skirt_{k}.stl" for k in ("left_x2", "right_x3", "power_RIGHT_x1")}
FOOT_STL = W + "/Anycubic Kossel Linear Plus Golf Ball Foot - 2767711/files/Kossel-Golf-Foot_v2.stl"
SKR_STL = W + "/Delta kossel linear plus SKR board holder - 3607356/files/Delta_kossel_skr1.3_holder_with_mosfet.stl"
_cache = {}

def _ld(p):
    if p not in _cache: _cache[p] = trimesh.load(p, force="mesh")
    return _cache[p].copy()

def frame():
    m = _ld(FRAME_STL)
    v = m.vertices.copy(); m.vertices = np.c_[v[:,0], 173.2 - v[:,2], v[:,1]]
    return m

def frame_parts():
    """split the frame into bodies (verticals, corners, rails...)."""
    return frame().split(only_watertight=False)

def M(t, up, n, origin):
    T = np.eye(4); T[:3,0] = t; T[:3,1] = up; T[:3,2] = n; T[:3,3] = origin; return T

def skirt(kind, side_ang, half):
    """kind: left_x2/right_x3/power_RIGHT_x1, side_ang: outward normal angle of the side,
    half: 'L' or 'R' as seen from outside."""
    m = _ld(SKIRT[kind]); n = vec(side_ang); up = np.array([0,0,1.0]); tr = np.cross(up, n)  # viewer-right
    # skirt local: x along, y up, z: 0 = front, 20 = back. local +x points viewer-LEFT.
    # global = n*(RAIL_OUTER_D+20 - z) + up*(y + SKIRT_BOTTOM_Z) + tr*along
    if half == "L":   along0, sgn = 0.0, -1.0           # along = -x
    else:             along0, sgn = SKIRT_LEN, -1.0       # along = 114.1 - x
    T = np.eye(4)
    T[:3,0] = sgn*tr; T[:3,1] = up; T[:3,2] = -n
    T[:3,3] = n*(RAIL_OUTER_D + SKIRT_D) + up*SKIRT_BOTTOM_Z + tr*along0
    m.apply_transform(T); return m

SIDES = {"AB": 270.0, "BC": 30.0, "CA": 150.0}   # outward normal angle of each side

def skirts(power_side="BC"):
    out = []
    for s, a in SIDES.items():
        out.append(skirt("left_x2", a, "L"))
        out.append(skirt("power_RIGHT_x1" if s == power_side else "right_x3", a, "R"))
    return out

def foot(tower):
    """foot STL: plate z 0..5 (z=0 face against corner), cup up. Installed: flipped, cup down.
    STL holes at y=44.3 (x=+37.3/-40.4), cup centre (-1.5,25.5)."""
    m = _ld(FOOT_STL)
    v = m.vertices.copy()
    cx = (37.3 + -40.4)/2
    v[:,0] -= cx; v[:,1] -= 44.3          # hole row on x axis, cup towards -y
    # map: stl -y (towards cup/tip) -> outward radial; z -> -Z
    a = TOWER_ANG[tower]; u = vec(a); t = np.cross([0,0,1.0], u)
    p = np.outer(-v[:,1], u) + np.outer(v[:,0], t) + np.outer(-v[:,2], [0,0,1.0])
    p += u*FOOT_HOLE_ROW_D - np.array([0,0,FOOT_RISER])
    m.vertices = p; m.invert() if np.linalg.det(np.c_[u,t,[0,0,-1]]) < 0 else None
    return m

def feet(): return [foot(k) for k in "ABC"]

def floor_plane(r=320):
    z = floor_z(); b = trimesh.creation.box((2*r, 2*r, 1.0)); b.apply_translation((0,0,z-0.5)); return b

def skr_holder():
    """Kellnis3Dee SKR holder with MOSFET (thing 3607356) - assumed clipped between rails B-C and C-A,
    deck flush with the frame underside, MOSFET end pointing at tower C.   PROV: confirm position."""
    m = _ld(SKR_STL); m.apply_translation((4.45, 31.7, 0.0)); return m
