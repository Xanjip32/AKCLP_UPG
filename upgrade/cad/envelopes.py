"""Moving-part envelopes (frame model has no carriages/arms): conservative boxes."""
import trimesh, numpy as np
from params import *
from common import vec
CARR_W, CARR_DEPTH = 28.0, 36.0     # carriage + belt clamp + arm-joint zone, inward of the tower inner face
def carriage_env(tower):
    b = trimesh.creation.box((CARR_W, CARR_DEPTH, VERT_TOP_Z - TOP_CORNER_H - 8 - CORNER_H))
    b.apply_translation((0, TOWER_R - EXTR/2 - CARR_DEPTH/2, CORNER_H + (VERT_TOP_Z - TOP_CORNER_H - 8 - CORNER_H)/2))
    b.apply_transform(trimesh.transformations.rotation_matrix(np.radians(TOWER_ANG[tower]-90), (0,0,1)))
    return b
