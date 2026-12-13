"""C1 under A7 (P150v3 coverage rule): for each planted query, v3 coverage against its donor (all sections, A6(iii)
leak filter applied). Reports the A3 definition (>= 50% of implant tokens covered) and the share reaching
>= 150 covered tokens (the P150 threshold; implants are 150 whitespace words, so fewer tokens). -> results/c1_planted_v3.json"""
import json, os, pickle, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from rescore_v3 import dedup_paras, qtokens, cov_v3
from index_r import iter_shard, RDIR
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "q")
truth = pickle.load(open(os.path.join(D, "ctl_truth.pkl"), "rb"))
ctl = pickle.load(open(os.path.join(D, "ctl.pkl"), "rb"))
U = np.load(os.path.join(D, "qindex.npz"))["U"]; DF = np.load(os.path.join(D, "df.npy"))
rk = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
pl = {k: t for k, t in truth.items() if t["kind"] == "planted"}
by = defaultdict(list)
for k, t in pl.items():
    by[rk[t["donor"]] // 5000].append(k)
res = {"verbatim": [], "edited": []}
for s, ks in sorted(by.items()):
    want = {pl[k]["donor"] for k in ks}
    docs = {a: b for a, b in iter_shard(os.path.join(RDIR, f"shard_{s:05d}.zst")) if a in want}
    for k in ks:
        t = pl[k]
        ids, lab, keep, sh = qtokens(dedup_paras(ctl[k]["paras"]))
        rsh = np.unique(fp.shingles(fp.tokens(fp.norm_bytes(docs[t["donor"]].decode("utf-8", "ignore")))[0]))
        cov = cov_v3(ids, np.zeros_like(lab), keep, sh, rsh, U, DF)
        ntok = len(fp.tokens(fp.norm_bytes(t["passage"]))[0])
        res["edited" if t["edited"] else "verbatim"].append((cov, ntok))
out = {}
for g, v in res.items():
    c = np.array(v)
    out[g] = {"n": len(c), "recovered_A3": int((c[:, 0] >= 0.5 * c[:, 1]).sum()), "rate_A3": float((c[:, 0] >= 0.5 * c[:, 1]).mean()),
              "reach_150_tokens": int((c[:, 0] >= 150).sum()), "median_implant_tokens": float(np.median(c[:, 1])),
              "median_cov_frac": float(np.median(c[:, 0] / np.maximum(c[:, 1], 1)))}
out["bars_A3"] = {"verbatim": 0.95, "edited": 0.80}
json.dump(out, open(os.path.join(ROOT, "results", "c1_planted_v3.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
