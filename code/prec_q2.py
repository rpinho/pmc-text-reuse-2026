"""Phase-2 referee precision (P2.3): pooled and per field (Wilson); precision-weighted P150v2 by field, using
the per-field phase-2 precision where >= 10 refereed pairs, else pooled. Writes results/q2_precision.csv
and results/q2_precision.json."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aggregate import wilson
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = pd.read_csv(os.path.join(ROOT, "private", "referee_q2.csv"))
failed = int((r.reason == "referee call failed").sum())
v = r[r.verdict != "UNSURE"].copy(); v["pl"] = v.verdict == "PLAGIARISM_LIKE"
k, n = int(v.pl.sum()), len(v); P = k / n; lo, hi = wilson(k, n)
F = pd.read_csv(os.path.join(ROOT, "results", "q2_field.csv"))
rows = []
for _, f in F.iterrows():
    g = v[v.field == f.field] if f.field != "ALL" else v
    kk, nn = int(g.pl.sum()), len(g)
    p = kk / nn if nn >= 10 else P
    plo, phi = wilson(kk, nn) if nn else (float("nan"), float("nan"))
    rows.append({"field": f.field, "n_papers": f.n, "P150v2_pct": f.P150v2_pct, "refereed": nn, "plag_like": kk,
                 "precision": round(kk / nn, 3) if nn else None, "prec_lo": round(plo, 3), "prec_hi": round(phi, 3),
                 "weight_used": round(p, 3), "P150v2_weighted_pct": round(f.P150v2_pct * p, 3)})
T = pd.DataFrame(rows); T.to_csv(os.path.join(ROOT, "results", "q2_precision.csv"), index=False)
S = {"jobs": int(len(r)), "unsure": int((r.verdict == "UNSURE").sum()), "failed_calls": failed,
     "pooled_precision": round(P, 3), "pooled_lo": round(lo, 3), "pooled_hi": round(hi, 3),
     "verdicts": r.verdict.value_counts().to_dict()}
json.dump(S, open(os.path.join(ROOT, "results", "q2_precision.json"), "w"), indent=1)
print(json.dumps(S, indent=1)); print(T.to_string(index=False))
