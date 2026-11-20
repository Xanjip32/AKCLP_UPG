"""Interference / clearance checks of new parts against reference geometry."""
import numpy as np, trimesh
def tm(wp, tol=0.1):
    import cadquery as cq, tempfile, os
    f = tempfile.mktemp(suffix=".stl"); cq.exporters.export(wp, f, tolerance=tol, angularTolerance=0.2)
    m = trimesh.load(f); os.remove(f); return m
def ivol(a, b):
    if not (np.all(a.bounds[0] <= b.bounds[1]) and np.all(b.bounds[0] <= a.bounds[1])): return 0.0
    try:
        r = trimesh.boolean.intersection([a, b], engine="manifold"); return float(r.volume) if not r.is_empty else 0.0
    except Exception as e: return -1.0
def _crop_pts(m, lo, hi, e=3.0):
    f = m.faces; tri = m.vertices[f]; tlo = tri.min(1); thi = tri.max(1)
    sel = np.all(tlo <= hi, 1) & np.all(thi >= lo, 1)
    if not sel.any(): return None
    sub = trimesh.Trimesh(m.vertices, f[sel], process=False)
    v, ff = trimesh.remesh.subdivide_to_size(sub.vertices, sub.faces, max_edge=e, max_iter=20)
    return np.vstack([v, v[ff].mean(1)])
def mindist(a, b, pad=15.0):
    """approx surface-to-surface min distance (+-~0.8 mm) using cropped dense point sets."""
    from scipy.spatial import cKDTree
    lo = np.maximum(a.bounds[0], b.bounds[0]) - pad; hi = np.minimum(a.bounds[1], b.bounds[1]) + pad
    pa = _crop_pts(a, lo, hi); pb = _crop_pts(b, lo, hi)
    if pa is None or pb is None: return 99.0
    d, _ = cKDTree(pb).query(pa, k=1, distance_upper_bound=pad + 5)
    return float(min(np.min(d), 99.0))
def report(name, part, refs, clr_req=0.0):
    rows = []
    if not part.is_volume: rows.append((name, "SELF", "not watertight", 0, "CHECK"))
    for rn, r in refs:
        v = ivol(part, r)
        if v == 0.0 and not (np.all(part.bounds[0]-12 <= r.bounds[1]) and np.all(r.bounds[0] <= part.bounds[1]+12)):
            continue
        d = mindist(part, r) if v <= 0.01 else 0.0
        ok = (v <= 0.01) and d >= clr_req - 1e-6
        rows.append((name, rn, round(v,2), round(d,2), "OK" if ok else "CHECK"))
    return rows
