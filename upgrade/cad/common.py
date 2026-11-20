import math, cadquery as cq, numpy as np
from params import *

def ang(deg):  return math.radians(deg)
def vec(deg):  return np.array([math.cos(ang(deg)), math.sin(ang(deg)), 0.0])
def side_normals(tower):
    a = TOWER_ANG[tower]; return vec(a-60), vec(a+60)

def line_isect(n1, d1, n2, d2):
    A = np.array([n1[:2], n2[:2]]); b = np.array([d1, d2]); p = np.linalg.solve(A, b); return np.array([p[0], p[1], 0.0])

def profile_prism(profile, p0, p1, n, ext=40.0, z0=0.0):
    """Extrude (h,d) profile along segment p0->p1; d along outward normal n; h along +Z (offset z0).
    Overlength by ext each side (trimmed later by miters)."""
    t = (p1 - p0); L = np.linalg.norm(t); t = t / L
    mid = (p0 + p1) / 2
    pl = cq.Plane(origin=tuple(mid + np.array([0,0,z0])), xDir=tuple(n), normal=tuple(np.cross(n, [0,0,1])))
    pts = [(d, h) for (h, d) in profile]
    return cq.Workplane(pl).polyline(pts).close().extrude(L/2 + ext, both=True)

def halfspace(point, normal, size=2000):
    """Solid filling {x : (x-point).normal >= 0}."""
    n = np.array(normal, float); n /= np.linalg.norm(n)
    pl = cq.Plane(origin=tuple(point), xDir=tuple(_perp(n)), normal=tuple(n))
    return cq.Workplane(pl).rect(size, size).extrude(size)

def _perp(n):
    a = np.array([0,0,1.0]) if abs(n[2]) < 0.9 else np.array([1.0,0,0]); v = np.cross(n, a); return v/np.linalg.norm(v)

def mitered_sweep(profile, path, normals, z0=0.0):
    """path: list of points (on back plane), normals: outward normal per segment."""
    segs = []
    for i in range(len(path)-1):
        s = profile_prism(profile, path[i], path[i+1], normals[i], z0=z0)
        d = path[i+1]-path[i]; d /= np.linalg.norm(d)
        if i == 0: s = s.intersect(halfspace(path[0], d))
        else:
            dp = path[i]-path[i-1]; dp/=np.linalg.norm(dp); m = dp + d
            s = s.intersect(halfspace(path[i], m))
        if i == len(path)-2: s = s.intersect(halfspace(path[-1], -d))
        else:
            dn = path[i+2]-path[i+1]; dn/=np.linalg.norm(dn); m = d + dn
            s = s.intersect(halfspace(path[i+1], -m))
        segs.append(s)
    out = segs[0]
    for s in segs[1:]: out = out.union(s)
    return out

def place(wp, tower):
    """Parts are modelled for tower C (90 deg); rotate to tower."""
    return wp.rotate((0,0,0),(0,0,1), TOWER_ANG[tower]-90.0)

def export(wp, name, folder="..", step=True):
    import os
    cq.exporters.export(wp, f"{folder}/stl/{name}.stl", tolerance=0.05, angularTolerance=0.1)
    if step: cq.exporters.export(wp, f"{folder}/step/{name}.step")
