import numpy as np, matplotlib, trimesh
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
L = np.array([0.35, -0.55, 0.75]); L /= np.linalg.norm(L)
def _col(m, c):
    k = 0.35 + 0.65*np.clip(m.face_normals @ L, 0, 1); c = np.array(matplotlib.colors.to_rgb(c)); return np.clip(c[None]*k[:,None], 0, 1)
def dec(m, n=6000):
    if len(m.faces) > n:
        try: return m.simplify_quadric_decimation(face_count=n)
        except Exception: return m
    return m
def render(items, out, views=((22,-70),), size=7, lim=None, titles=None, labels=(), dpi=80, sup=None, zoom=1.25, hscale=1.0):
    fig = plt.figure(figsize=(size*len(views), size*hscale))
    if lim is None:
        allv = np.vstack([m.vertices for m,_ in items]); lo, hi = allv.min(0), allv.max(0)
    else: lo, hi = np.array(lim[0]), np.array(lim[1])
    c = (lo+hi)/2; r = (hi-lo).max()/2
    for i, (el, az) in enumerate(views):
        ax = fig.add_subplot(1, len(views), i+1, projection="3d")
        # painter: sort all faces by depth
        az_r, el_r = np.radians(az), np.radians(el)
        eye = np.array([np.cos(el_r)*np.cos(az_r), np.cos(el_r)*np.sin(az_r), np.sin(el_r)])
        tris, cols = [], []
        for m, col in items:
            tris.append(m.vertices[m.faces]); cols.append(_col(m, col))
        tris = np.concatenate(tris); cols = np.concatenate(cols)
        order = np.argsort((tris.mean(1) @ eye)); tris, cols = tris[order], cols[order]
        ax.add_collection3d(Poly3DCollection(tris, facecolors=cols, edgecolor="none"))
        for (p, txt) in labels: ax.text(*p, txt, fontsize=12, weight="bold", color="crimson")
        if lim is None:
            ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r); asp = (1,1,1)
        else:
            ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2]); asp = tuple(hi - lo)
        ax.view_init(el, az); ax.set_box_aspect(asp, zoom=zoom); ax.set_axis_off()
        if titles: ax.set_title(titles[i], fontsize=13)
    if sup: fig.suptitle(sup, fontsize=14, y=0.995)
    plt.subplots_adjust(left=0, right=1, bottom=0, top=0.87 if sup else 0.95, wspace=0); plt.savefig(out, dpi=dpi); plt.close()
