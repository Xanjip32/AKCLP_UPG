"""Vertical tower cover: angular DV-style shell over the OUTER face of each tower 2020.
Snaps into the outer-face slot with arrow clips; side walls locate on the 2020 sides.
Split into TC_SECTIONS keyed sections (plug joint). Modelled for tower C, same part on A/B."""
import numpy as np, cadquery as cq
from params import *
from common import *

YC = TOWER_R; YO = TOWER_R + EXTR/2; YI = TOWER_R - EXTR/2     # centre, outer face, inner face
XW = EXTR/2 + CLR_FIT                                           # inner half width
def outer_poly():
    xo = XW + TC_WALL; y0 = YI + TC_BACK_END
    return [(-xo, y0), (-xo, YO + 2.0), (-9.0, YO + TC_NOSE_OUT), (9.0, YO + TC_NOSE_OUT), (xo, YO + 2.0), (xo, y0)]
def cavity_poly(off=0.0):
    y0 = YO + CLR_FIT + TC_WALL - off; y1 = YO + TC_NOSE_OUT - TC_WALL + off
    return [(-(7.0+off), y0), (-(4.8+off), y1), (4.8+off, y1), (7.0+off, y0)]
def clip(z0):
    """arrow clip: two prongs into the outer slot, in plan (x,y), extruded TC_CLIP_LEN."""
    ytop = YO + CLR_FIT + 0.01; ylip = YO - SLOT_LIP - 0.3; ytip = YO - CLIP_DEPTH
    g = CLIP_GAP/2; n = CLIP_NECK_HALF; b = SLOT_W/2 + CLIP_BARB_OVER
    prong = [(g, ytop), (n, ytop), (n, ylip), (b, ylip), (b, ylip - 0.6), (n - 0.3, ytip), (g, ytip)]
    wp = cq.Workplane("XY").workplane(offset=z0)
    a = wp.polyline(prong).close().extrude(TC_CLIP_LEN)
    bm = wp.polyline([(-x, y) for x, y in prong]).close().extrude(TC_CLIP_LEN)
    return a.union(bm)

def section(i, n=TC_SECTIONS, z0=TC_Z0, z1=TC_Z1):
    L = (z1 - z0)/n; za = z0 + i*L; zb = za + L
    prof = cq.Workplane("XY").workplane(offset=za).polyline(outer_poly()).close().extrude(L)
    env = cq.Workplane("XY").workplane(offset=za - 1).center(0, (YI + YO + CLR_FIT)/2 - 5).rect(2*XW, EXTR + CLR_FIT + 10).extrude(L + 2)
    cz = za + (3.0 if i > 0 else 0.0)
    cav = cq.Workplane("XY").workplane(offset=cz - 1 if i == 0 else cz).polyline(cavity_poly()).close().extrude(L + 2)
    s = prof.cut(env).cut(cav)
    # clips
    zc = za + 20.0
    while zc + TC_CLIP_LEN < zb - 15.0:
        s = s.union(clip(zc)); zc += TC_CLIP_PITCH
    # joint plug on the bottom of sections 1.. (enters the cavity of the section below)
    if i > 0:
        plug = cq.Workplane("XY").workplane(offset=za - TC_PLUG).polyline(cavity_poly(-CLR_FIT/2)).close().extrude(TC_PLUG + 0.5)
        s = s.union(plug)
    # release notch for a flat screwdriver on both sides of the bottom edge (pry clips free)
    for sx in (-1, 1):
        notch = cq.Workplane("XY").workplane(offset=za - 0.1).center(sx*(XW + TC_WALL), YO - 2).rect(3.0, 6.0).extrude(3.0)
        s = s.cut(notch)
    # optional M3 screw holes through the nose into a T-nut in the outer slot (one per section, near the bottom)
    hz = za + 10.0
    pl = cq.Plane(origin=(0, YO + TC_NOSE_OUT + 1, hz), xDir=(1, 0, 0), normal=(0, -1, 0))
    s = s.cut(cq.Workplane(pl).circle(1.7).extrude(TC_NOSE_OUT + 3))
    return s

def build_all(): return [section(i) for i in range(TC_SECTIONS)]
if __name__ == "__main__":
    for i, s in enumerate(build_all()):
        bb = s.val().BoundingBox(); print(i, round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), round(bb.zmin,1), round(bb.zmax,1), s.val().isValid())
        # export print-oriented: stand upright, joint plug up? -> put section bottom at z=0, flipped so plug points up
        p = s.translate((0, -YC, -bb.zmin)) if i == 0 else s.rotate((0,0,0),(1,0,0),180).translate((0,0,0))
        bbp = p.val().BoundingBox(); p = p.translate((0, -(bbp.ymin+bbp.ymax)/2, -bbp.zmin))
        export(p, f"tower_cover_{i+1}")
