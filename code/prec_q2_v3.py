"""A7: phase-2 P150v3 referee precision and the precision-weighted rate.
Estimator: sum over fields of K_f * p_f / N, with K_f the field's flag count and p_f its decided positive share
(UNSURE dropped). Conditional 95% interval from the stratified variance sum_f K_f^2 (1 - m_f/K_f) p_f (1-p_f)/(m_f-1)
/ N^2 (flag counts held fixed; ignores paper sampling, referee error and clustering). Sensitivity: UNSURE as
negative. -> results/q2v3_precision.csv, results/q2v3_precision.json"""
import json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aggregate import wilson
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = pd.read_csv(os.path.join(ROOT, "private", "referee_q2v3.csv"))
F = pd.read_csv(os.path.join(ROOT, "results", "q2v3_field.csv"))
F = F[F.field != "ALL"]
N = int(F.n.sum())
rows, est, var, est_uneg = [], 0.0, 0.0, 0.0
for _, f in F.iterrows():
    g = r[r.field == f.field]
    d = g[g.verdict != "UNSURE"]
    K, m, k = int(f.P150v3_k), len(d), int((d.verdict == "PLAGIARISM_LIKE").sum())
    p = k / m if m else 0.0
    lo, hi = wilson(k, m) if m else (np.nan, np.nan)
    est += K * p
    est_uneg += K * (k / len(g) if len(g) else 0.0)
    if m > 1:
        var += K ** 2 * max(0.0, 1 - m / K) * p * (1 - p) / (m - 1)
    rows.append({"field": f.field, "n_papers": int(f.n), "flags": K, "raw_pct": round(100 * K / f.n, 4),
                 "refereed": int(len(g)), "decided": m, "plag_like": k, "precision": round(p, 3),
                 "prec_lo": round(lo, 3), "prec_hi": round(hi, 3), "weighted_pct": round(100 * K * p / f.n, 4)})
T = pd.DataFrame(rows); T.to_csv(os.path.join(ROOT, "results", "q2v3_precision.csv"), index=False)
rate = est / N; se = np.sqrt(var) / N
d = r[r.verdict != "UNSURE"]
S = {"N": N, "flags": int(F.P150v3_k.sum()), "raw_rate_pct": 100 * F.P150v3_k.sum() / N,
     "jobs": int(len(r)), "unsure": int((r.verdict == "UNSURE").sum()),
     "failed_calls": int((r.reason == "referee call failed").sum()),
     "sample_positive_share": float((d.verdict == "PLAGIARISM_LIKE").mean()),
     "flag_weighted_precision": est / F.P150v3_k.sum(),
     "weighted_rate_pct": 100 * rate, "weighted_rate_ci95_pct": [100 * (rate - 1.96 * se), 100 * (rate + 1.96 * se)],
     "one_in": 1 / rate, "weighted_rate_unsure_negative_pct": 100 * est_uneg / N,
     "verdicts": r.verdict.value_counts().to_dict()}
json.dump(S, open(os.path.join(ROOT, "results", "q2v3_precision.json"), "w"), indent=1)
print(json.dumps(S, indent=1)); print(T.to_string(index=False))
