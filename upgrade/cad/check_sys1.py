import numpy as np, json
from params import *
import params; params.FOOT_RISER = GOLF_RISER
import importlib, refs; importlib.reload(refs)
import assembly as A, check
frame = refs.frame().split(only_watertight=False)
REF = [(f"frame{i}", p) for i, p in enumerate(frame)] + [(f"skirt{i}", s) for i, s in enumerate(refs.skirts())] + \
      [(f"foot_{k}", f) for k, f in zip("ABC", refs.feet())] + [(f"riser_{k}", r) for k, r in zip("ABC", A.risers())] + \
      [("skr_holder", refs.skr_holder())] + [(f"carriage_env_{k}", A.envelopes.carriage_env(k)) for k in "ABC"]
P = A.new_parts("V1"); B = A.bought("V1"); rows = []
mod, plug = A.pw.inlet_module(); B["plug_env"] = A.T(plug)
allp = list(P.items()) + list(B.items())
for i, (n, m) in enumerate(allp):
    rows += check.report(n, m, REF + [(n2, m2) for j, (n2, m2) in enumerate(allp) if j > i])
bad = [r for r in rows if r[4] != "OK"]
print("V1+base pairs", len(rows), "problems", len(bad))
for r in bad: print("  ", r)
json.dump(rows, open("checks_v1.json", "w"), default=str)
