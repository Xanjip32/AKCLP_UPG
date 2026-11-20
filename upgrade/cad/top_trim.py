"""Top trim V1: 3 angular top caps over the top corners + 6 fascia halves on the top horizontals.
V2 reuses all of it (spool tower bolts into the top-rail slots at the fascia joints)."""
import numpy as np, cadquery as cq, trimesh
from params import *
from common import *
import corner_cover as cc

def top_corner_hull(tower="C", off=1.5):
    import refs
    parts = refs.frame().split(only_watertight=False)
    u = vec(TOWER_ANG[tower])
    cand = [p for p in parts if p.bounds[0][2] > TOP_Z0 - 1 and abs(p.extents[2] - TOP_CORNER_H) < 1 and np.dot(p.centroid, u) > 120]
    pts = np.vstack([c.vertices[:, :2] for c in cand])
    from shapely.geometry import MultiPoint
    return MultiPoint(pts).convex_hull.buffer(off, join_style=2)

def clip_on_plane(n, t, along, zc, length=TC_CLIP_LEN):
    """arrow clip into the outer slot of a horizontal rail: slot axis along t, at height zc."""
    import tower_cover as tc
    ytop = CLR_FIT + 0.01; ylip = -SLOT_LIP - 0.3; ytip = -CLIP_DEPTH
    g = CLIP_GAP/2; nn = CLIP_NECK_HALF; b = SLOT_W/2 + CLIP_BARB_OVER
    prong = [(g, ytop), (nn, ytop), (nn, ylip), (b, ylip), (b, ylip-0.6), (nn-0.3, ytip), (g, ytip)]
    # local: x -> vertical (Z), y -> outward normal n, extrude along t
    origin = n*RAIL_OUTER_D + t*(along - length/2) + np.array([0,0,zc])
    xd = np.array([0,0,1.0]) if np.dot(np.cross(t, [0,0,1.0]), n) > 0 else np.array([0,0,-1.0])   # keep plane +y = outward n
    pl = cq.Plane(origin=tuple(origin), xDir=tuple(xd), normal=tuple(t))
    a = cq.Workplane(pl).polyline([(x, y) for x, y in prong]).close().extrude(length)
    b2 = cq.Workplane(pl).polyline([(-x, y) for x, y in prong]).close().extrude(length)
    boss = cq.Workplane(pl).center(0, (ytop + 17.5)/2).rect(9.0, 17.5 - ytop + 0.4).extrude(length)   # ties the clip to the 3 mm skin
    return a.union(b2).union(boss)

def cap(tower="C"):
    u = vec(TOWER_ANG[tower]); n1, n2 = side_normals(tower)
    t1 = cc.side_dir_to_tower(n1, u); t2 = cc.side_dir_to_tower(n2, u)
    d = RAIL_OUTER_D
    P0 = n2*d + t2*CAP_ALONG; P1 = line_isect(n2, d, u, CC_NOSE_D); P2 = line_isect(u, CC_NOSE_D, n1, d); P3 = n1*d + t1*CAP_ALONG
    band = mitered_sweep(TOP_PROFILE, [P0, P1, P2, P3], [n2, u, n1], z0=TOP_Z0)
    # roof over the corner: hull of the top corner + the band's inner region
    from shapely.geometry import Polygon
    hull = top_corner_hull(tower)
    band_in = Polygon([tuple(P0[:2]), tuple(P1[:2]), tuple(P2[:2]), tuple(P3[:2])])
    roof2d = hull.union(band_in.convex_hull).convex_hull
    # keep the roof outside the belt/idler zone? the idlers sit inside the corner footprint, roof is above them
    zr = TOP_Z0 + TOP_H - TOP_ROOF_T
    roof = cq.Workplane("XY").workplane(offset=zr).polyline(list(roof2d.exterior.coords)[:-1]).close().extrude(TOP_ROOF_T)
    c = band.union(roof)
    # trim roof to the band's outer outline
    # clips into the rail outer slots on both side segments (rail centre z = TOP_RAIL_Z)
    for n, t in ((n1, t1), (n2, t2)):
        c = c.union(clip_on_plane(n, t, CAP_ALONG + 12, TOP_RAIL_Z))      # on the rail (rail ends 150 from the side midpoint)
    # key pocket at both cap ends for the fascia plug (fascia supplies the plug)
    # PTFE guide (4 mm OD tube) through the nose roof for V2 filament routing
    pg = u*(CC_NOSE_D + 8) + np.array([0,0,zr - 1])
    c = c.cut(cq.Workplane("XY").workplane(offset=zr - 2).center(pg[0], pg[1]).circle(2.15).extrude(TOP_ROOF_T + 4))
    return c

def fascia(side="AB", half="R"):
    """fascia half on the side whose outward normal angle is SIDES[side]; half R/L seen from outside."""
    a = {"AB": 270.0, "BC": 30.0, "CA": 150.0}[side]
    n = vec(a); t = np.cross([0,0,1.0], n)   # viewer-right
    s = 1 if half == "R" else -1
    g = CLR_GAP/2
    P0 = n*RAIL_OUTER_D + t*s*g; P1 = n*RAIL_OUTER_D + t*s*(CAP_ALONG - g)
    f = mitered_sweep(TOP_PROFILE, [P0, P1], [n], z0=TOP_Z0)
    for al in FASCIA_CLIPS:
        f = f.union(clip_on_plane(n, t*s, al, TOP_RAIL_Z))
    # plug at the cap end: 10 mm key block inside the profile pocket, enters the cap
    pl = cq.Plane(origin=tuple(P1 + n*9 + np.array([0,0,TOP_Z0 + 15])), xDir=tuple(t*s), normal=tuple(n))
    key = cq.Workplane(pl).center(-6, 0).rect(12, 8).extrude(8.4).union(cq.Workplane(pl).center(2, 0).rect(4.01, 8).extrude(7.5))   # fused inside, 4 mm tongue into the cap
    f = f.union(key)
    return f

if __name__ == "__main__":
    c = cap("C"); bb = c.val().BoundingBox(); print("cap", round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), c.val().isValid())
    # print orientation: roof down on the bed
    export(c.rotate((0,0,0),(1,0,0),180).translate((0, 0, TOP_Z0 + TOP_H)), "top_cap")
    f = fascia("AB", "R"); bb = f.val().BoundingBox(); print("fascia", round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), f.val().isValid())
    export(f.translate((0, 0, -TOP_Z0)), "top_fascia_R")
    f = fascia("AB", "L"); export(f.translate((0, 0, -TOP_Z0)), "top_fascia_L")
