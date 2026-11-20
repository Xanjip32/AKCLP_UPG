import trimesh
from params import *; import refs, check, envelopes, tower_cover as tc
from common import place
parts = refs.frame().split(only_watertight=False)
rows=[]
for k in "ABC":
    secs = [check.tm(place(s, k)) for s in tc.build_all()]
    for i, m in enumerate(secs):
        refl = [(f"frame{j}", p) for j,p in enumerate(parts)] + [("carriage_env_"+k, envelopes.carriage_env(k))]
        rows += check.report(f"tower_cover_{k}{i+1}", m, refl, clr_req=0.0)
for r in rows: print(r)
