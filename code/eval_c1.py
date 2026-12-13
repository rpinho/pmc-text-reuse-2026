"""C1 planted-copy recovery (FREEZE 8, A3). Writes results/c1_planted.json (aggregate only)."""
import json, os, pickle, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
truth = pickle.load(open(os.path.join(ROOT, "data/q/ctl_truth.pkl"), "rb"))
al = pickle.load(open(os.path.join(ROOT, "data/q/aligned.pkl"), "rb"))
by = {}
for p in al:
    by.setdefault(p["q"], {})[p["r"]] = p
res = {"verbatim": [0, 0], "edited": [0, 0]}
covs = {"verbatim": [], "edited": []}
for k, t in truth.items():
    if t["kind"] != "planted":
        continue
    g = "edited" if t["edited"] else "verbatim"
    ntok = len(fp.tokens(fp.norm_bytes(t["passage"]))[0])
    p = by.get(k, {}).get(t["donor"])
    cov = (p["cov_nm"] + p["cov_m"]) if p else 0
    res[g][1] += 1
    res[g][0] += cov >= 0.5 * ntok
    covs[g].append(cov / max(1, ntok))
out = {g: {"recovered": a, "n": n, "rate": a / n, "median_cov_frac": float(np.median(covs[g]))} for g, (a, n) in res.items()}
out["bars"] = {"verbatim": 0.95, "edited": 0.80}
out["pass"] = out["verbatim"]["rate"] >= 0.95 and out["edited"]["rate"] >= 0.80
os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "results/c1_planted.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
