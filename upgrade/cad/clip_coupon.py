"""Snap-fit test coupon: 5 short tower-cover segments with different arrow-clip barb overlaps.
Variant number = number of notches on the top edge. Print upright, 0.2 mm layers, same material as covers."""
import cadquery as cq, params
import importlib
VARIANTS = [(1, 0.4), (2, 0.6), (3, 0.8), (4, 1.0), (5, 1.2)]   # (id, barb overlap mm)
def build():
    parts = []
    for k, (vid, over) in enumerate(VARIANTS):
        params.CLIP_BARB_OVER = over
        import tower_cover as tc; importlib.reload(tc)
        L = 20.0
        prof = cq.Workplane("XY").polyline(tc.outer_poly()).close().extrude(L)
        env = cq.Workplane("XY").workplane(offset=-1).center(0, (tc.YI + tc.YO + params.CLR_FIT)/2 - 5).rect(2*tc.XW, params.EXTR + params.CLR_FIT + 10).extrude(L + 2)
        cav = cq.Workplane("XY").workplane(offset=-1).polyline(tc.cavity_poly()).close().extrude(L + 2)
        s = prof.cut(env).cut(cav).union(tc.clip(4.0))
        for j in range(vid):   # id notches on the top edge of the nose
            s = s.cut(cq.Workplane("XY").workplane(offset=L - 1.5).center(-6 + j*3, tc.YO + params.TC_NOSE_OUT).rect(1.2, 3).extrude(2))
        s = s.translate((k*32.0 - 64.0, -tc.YC, 0))
        parts.append(s)
    out = parts[0]
    for p in parts[1:]: out = out.union(p)
    params.CLIP_BARB_OVER = 0.8
    return out
if __name__ == "__main__":
    from common import export
    c = build(); bb = c.val().BoundingBox(); print("coupon", round(bb.xlen,1), round(bb.ylen,1), round(bb.zlen,1), c.val().isValid())
    export(c, "clip_coupon")
