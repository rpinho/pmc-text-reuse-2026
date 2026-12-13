"""Phase-2 rates (FREEZE_P2): by field (P150 v1 and P150v3, Wilson CIs, chi2), NOMETA counts, year
with P2.4 recency checks. Writes results/q2v3_field.csv, results/q2v3_year.csv, results/q2v3_summary.json."""
import gc, json, os, pickle, sys
import numpy as np, pandas as pd
from scipy.stats import chi2_contingency
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aggregate import wilson
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV = os.path.join(ROOT, "private")


def ci(k, n):
    lo, hi = wilson(k, n)
    return round(100 * k / n, 3), round(100 * lo, 3), round(100 * hi, 3)


if __name__ == "__main__":
    samp = pd.read_csv(os.path.join(ROOT, "data", "q2_sample.csv"))[["s3", "field", "Year"]].rename(columns={"s3": "key"})
    O, nometa, rec_b, rec_c = [], set(), set(), set()
    for c in range(20):
        O.append(pd.read_csv(os.path.join(PRIV, f"q2c{c}_v3_outcomes.csv")))
        rmeta = pickle.load(open(os.path.join(ROOT, "data", f"q2c{c}", "rmeta.pkl"), "rb"))
        q = None; gc.collect()
        q = {k: str((v or {}).get("meta", {}).get("date") or "") for k, v in
             pickle.load(open(os.path.join(ROOT, "data", f"q2c{c}", "q.pkl"), "rb")).items()}
        gc.collect()
        for p in pickle.load(open(os.path.join(PRIV, f"q2c{c}_pairs.pkl"), "rb")):
            if p.get("cat") == "NOMETA" and p["cov_nm"] >= 150 and not p.get("same_work"):
                nometa.add(p["q"])
        for p in pickle.load(open(os.path.join(PRIV, f"q2c{c}_v3_pairs.pkl"), "rb")):
            if p["direction"] == "r_earlier" and not p["v2_excl_i"] and p["cov_nm_v3"] >= 150:
                rd = str((rmeta.get(p["r"]) or {}).get("date") or "")
                qd = q[p["q"]]
                if rd[:4].isdigit() and int(rd[:4]) <= 2015:
                    rec_b.add(p["q"])
                if rd[:4].isdigit() and qd[:4].isdigit() and int(rd[:6]) <= int(qd[:6]) - 200:
                    rec_c.add(p["q"])
    o = pd.concat(O); o = o[o.in_Q].merge(samp, on="key")
    o["NOMETA150"] = o.key.isin(nometa).astype(int)
    o["UB150v3"] = ((o.P150v3 == 1) | ((o.NOMETA150 == 1))).astype(int)
    o["P150v3_r2015"] = o.key.isin(rec_b).astype(int)
    o["P150v3_gap2y"] = o.key.isin(rec_c).astype(int)
    rows = []
    for f, g in list(o.groupby("field")) + [("ALL", o)]:
        n = len(g); r = {"field": f, "n": n}
        for col in ["P150", "P150v3", "NOMETA150", "UB150v3", "AU150", "CI150", "DUP", "P50"]:
            k = int(g[col].sum()); r[col + "_k"] = k
            r[col + "_pct"], r[col + "_lo"], r[col + "_hi"] = ci(k, n)
        rows.append(r)
    F = pd.DataFrame(rows); F.to_csv(os.path.join(ROOT, "results", "q2v3_field.csv"), index=False)
    cls = o[o.field != "F00 Unclassified"]
    c2, p2, _, _ = chi2_contingency(pd.crosstab(cls.field, cls.P150v3))
    fr = F[(F.field != "ALL") & (F.field != "F00 Unclassified")]
    non = sum(1 for _, a in fr.iterrows() for _, b in fr.iterrows()
              if a.field < b.field and (a.P150v3_hi < b.P150v3_lo or b.P150v3_hi < a.P150v3_lo))
    Y = []
    for y, g in o.groupby("Year"):
        n = len(g); r = {"year": int(y), "n": n}
        for col in ["P150", "P150v3", "P150v3_r2015", "P150v3_gap2y"]:
            k = int(g[col].sum()); r[col + "_k"] = k; r[col + "_pct"], r[col + "_lo"], r[col + "_hi"] = ci(k, n)
        Y.append(r)
    Y = pd.DataFrame(Y); Y.to_csv(os.path.join(ROOT, "results", "q2v3_year.csv"), index=False)
    flagged = int(o.P150v3.sum())
    S = {"n": int(len(o)), "P150v3_k": flagged, "NOMETA150_k": int(o.NOMETA150.sum()),
         "nometa_share_of_flagged": float(o.NOMETA150.sum() / max(flagged, 1)),
         "chi2_fields_v3": float(c2), "p_fields_v3": float(p2), "nonoverlap_pairs_v3": int(non)}
    json.dump(S, open(os.path.join(ROOT, "results", "q2v3_summary.json"), "w"), indent=1)
    print(json.dumps(S, indent=1))
    print(F[["field", "n", "P150_pct", "P150v3_k", "P150v3_pct", "P150v3_lo", "P150v3_hi", "NOMETA150_k"]].to_string(index=False))
    print(Y[["year", "n", "P150v3_pct", "P150v3_r2015_pct", "P150v3_gap2y_pct"]].to_string(index=False))
