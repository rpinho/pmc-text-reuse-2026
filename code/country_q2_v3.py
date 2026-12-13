"""Phase-2 country (P2.5) and institution (embedded ROR only; P2.2 gate failed) tables for P150v3 and P150.
Country: JATS country, else embedded-ROR country, else last comma field of the affiliation (A4).
Writes results/q2v3_country.csv (n >= 100, alphabetical, not ranked), private/q2v3_institution.csv (n >= 50, not released)."""
import gc, os, pickle, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aggregate import iso, load_ror, wilson
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV = os.path.join(ROOT, "private")

if __name__ == "__main__":
    ror = load_ror()
    O, meta = [], []
    for c in range(20):
        O.append(pd.read_csv(os.path.join(PRIV, f"q2c{c}_v3_outcomes.csv")))
        q = None; gc.collect()
        q = {k: ((v or {}).get("meta", {}).get("first_aff") or {}) for k, v in
             pickle.load(open(os.path.join(ROOT, "data", f"q2c{c}", "q.pkl"), "rb")).items()}
        gc.collect()
        for k, fa in q.items():
            rid = fa.get("ror") or ""
            cc = iso(fa.get("country"))
            if not cc and rid in ror:
                cc = ror[rid][1] or None
            if not cc and fa.get("text"):
                cc = iso(fa["text"].split(",")[-1])
            meta.append({"key": k, "country": cc or "unknown", "ror": rid if rid in ror else "",
                         "inst": ror[rid][0] if rid in ror else ""})
    o = pd.concat(O); o = o[o.in_Q].merge(pd.DataFrame(meta), on="key")
    unk = float((o.country == "unknown").mean()); share_ror = float((o.ror != "").mean())

    def tab(df, by, minn):
        rows = []
        for key, g in df.groupby(by):
            n = len(g)
            if n < minn:
                continue
            r = dict(zip(by, key if isinstance(key, tuple) else (key,))); r["n"] = n
            for col in ["P150v3", "P150"]:
                k = int(g[col].sum()); lo, hi = wilson(k, n)
                r[col + "_k"] = k; r[col + "_pct"] = round(100 * k / n, 3)
                r[col + "_lo"] = round(100 * lo, 3); r[col + "_hi"] = round(100 * hi, 3)
            rows.append(r)
        return pd.DataFrame(rows).sort_values(by[0])
    C = tab(o[o.country != "unknown"], ["country"], 100)
    C.to_csv(os.path.join(ROOT, "results", "q2v3_country.csv"), index=False)
    I = tab(o[o.ror != ""], ["ror", "inst"], 50)
    I.to_csv(os.path.join(PRIV, "q2v3_institution.csv"), index=False)
    import json
    json.dump({"n": int(len(o)), "unknown_country_n": int((o.country == "unknown").sum()),
               "in_country_table_n": int(C.n.sum()), "embedded_ror_n": int((o.ror != "").sum()),
               "countries_n_ge_100": int(len(C)), "institutions_n_ge_50": int(len(I)),
               "institutions_zero_flags": int((I.P150v3_k == 0).sum()), "institutions_max_flags": int(I.P150v3_k.max())},
              open(os.path.join(ROOT, "results", "q2v3_country_summary.json"), "w"), indent=1)
    print({"n": len(o), "unknown_country_share": round(unk, 4), "share_with_embedded_ror": round(share_ror, 4),
           "countries_n_ge_100": len(C), "institutions_n_ge_50": len(I)})
