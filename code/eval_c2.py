"""C2 Retraction Watch recall (FREEZE 8, A3). Aggregate only -> results/c2_retraction_watch.json"""
import json, os, pickle
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
truth = pickle.load(open(os.path.join(ROOT, "data/q/ctl_truth.pkl"), "rb"))
o = pd.read_csv(os.path.join(ROOT, "private/pilot_outcomes.csv")).set_index("key")
out = {}
for kind, rule in (("rw_plag", lambda r: r.P150 or r.CI150), ("rw_dup", lambda r: r.AU150 or r.DUP)):
    ks = [k for k, t in truth.items() if t["kind"] == kind and k in o.index]
    hit = sum(bool(rule(o.loc[k])) for k in ks)
    extra = {c: int(o.loc[ks, c].astype(bool).sum()) for c in ["P50", "P150", "P300", "CI150", "AU150", "DUP", "P150_meth"]}
    out[kind] = {"n": len(ks), "flagged": hit, "rate": hit / max(1, len(ks)), "by_outcome": extra}
json.dump(out, open(os.path.join(ROOT, "results/c2_retraction_watch.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
