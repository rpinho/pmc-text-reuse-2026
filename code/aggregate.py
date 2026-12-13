"""Public aggregate tables (FREEZE section 6, amendment A4). No per-paper rows are written to results/.
Usage: aggregate.py OUTCOMES.csv"""
import glob, json, os, pickle, re, sys
import numpy as np, pandas as pd, pycountry
from scipy.stats import chi2_contingency
import statsmodels.formula.api as smf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
OUTS = ["P150", "P50", "P300", "PFRAC", "P150_amb", "P150_meth", "CI150", "AU150", "DUP"]
ALIAS = {"usa": "US", "united states of america": "US", "u.s.a.": "US", "us": "US", "uk": "GB",
         "england": "GB", "scotland": "GB", "wales": "GB", "northern ireland": "GB", "p.r. china": "CN",
         "pr china": "CN", "people's republic of china": "CN", "china": "CN", "korea": "KR", "south korea": "KR",
         "republic of korea": "KR", "korea, republic of": "KR", "iran": "IR", "russia": "RU", "taiwan": "TW",
         "vietnam": "VN", "viet nam": "VN", "turkey": "TR", "türkiye": "TR", "turkiye": "TR", "czech republic": "CZ",
         "the netherlands": "NL", "netherlands": "NL", "brasil": "BR", "hong kong": "HK", "macau": "MO",
         "macao": "MO", "syria": "SY", "tanzania": "TZ", "bolivia": "BO", "venezuela": "VE", "laos": "LA",
         "moldova": "MD", "palestine": "PS", "ivory coast": "CI", "cote d'ivoire": "CI", "kosovo": "XK"}


def iso(name):
    if not name:
        return None
    n = re.sub(r"[\s.;,]+$", "", name.strip()).lower()
    n = re.sub(r"\d", "", n).strip(" ,.-")
    if not n:
        return None
    if n in ALIAS:
        return ALIAS[n]
    try:
        return pycountry.countries.lookup(n).alpha_2
    except LookupError:
        return None


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def table(df, by, minn=0):
    rows = []
    for g, s in df.groupby(by):
        n = len(s)
        if n < minn:
            continue
        r = {"group": g if not isinstance(g, tuple) else " | ".join(map(str, g)), "n": n}
        for o in OUTS:
            k = int(s[o].sum())
            lo, hi = wilson(k, n)
            r[f"{o}_k"] = k
            r[f"{o}_rate"] = round(k / n, 5)
            r[f"{o}_lo"] = round(lo, 5)
            r[f"{o}_hi"] = round(hi, 5)
        rows.append(r)
    return pd.DataFrame(rows)


def load_ror():
    fn = sorted(glob.glob(os.path.join(ROOT, "sources", "ror", "*ror-data*.json")))
    fn = [f for f in fn if "schema_v2" in f] or fn
    d = json.load(open(fn[-1]))
    out = {}
    for o in d:
        rid = o["id"].rsplit("/", 1)[-1]
        name = next((x["value"] for x in o.get("names", []) if "ror_display" in x.get("types", [])), "")
        cc = ""
        if o.get("locations"):
            cc = o["locations"][0].get("geonames_details", {}).get("country_code", "")
        out[rid] = (name, cc, ",".join(o.get("types", [])))
    return out


DEPT = re.compile(r"\b(?:Department|Dept\.?|Division|School|Faculty|Institute)\s+of\s+([^,;]+)", re.I)


def dept(t):
    m = DEPT.search(t or "")
    if not m:
        return None
    d = re.sub(r"\s+", " ", m.group(1)).strip().lower()
    d = re.sub(r"^(the )", "", d)
    return d[:60]


if __name__ == "__main__":
    os.makedirs(RES, exist_ok=True)
    out = pd.read_csv(sys.argv[1])
    out = out[out.in_Q]
    samp = pd.read_csv(os.path.join(ROOT, "data", "q_sample.csv"))
    samp["key"] = samp.s3
    q = pickle.load(open(os.path.join(ROOT, "data", "q", "q.pkl"), "rb"))
    ror = load_ror()
    meta = []
    for k in out.key:
        fa = (q[k]["meta"].get("first_aff") or {}) if q.get(k) else {}
        rid = fa.get("ror") or ""
        c = iso(fa.get("country"))
        if not c and rid in ror:  # A4
            c = ror[rid][1] or None
        if not c and fa.get("text"):
            c = iso(fa["text"].split(",")[-1])
        meta.append({"key": k, "country": c or "unknown", "ror": rid if rid in ror else "no ROR",
                     "inst": ror[rid][0] if rid in ror else "no ROR", "inst_type": ror[rid][2] if rid in ror else "",
                     "dept": dept(fa.get("text"))})
    df = out.merge(samp[["key", "field", "Year"]], on="key").merge(pd.DataFrame(meta), on="key")
    for o in OUTS:
        df[o] = df[o].astype(int)
    print("n", len(df))
    table(df, "field").to_csv(os.path.join(RES, "table_field.csv"), index=False)
    table(df, "Year").to_csv(os.path.join(RES, "table_year.csv"), index=False)
    table(df, "country", 100).to_csv(os.path.join(RES, "table_country.csv"), index=False)
    ti = table(df[df.ror != "no ROR"], ["ror", "inst"], 50)
    ti.to_csv(os.path.join(ROOT, "private", "table_institution.csv"), index=False)
    table(df, ["field", "country"], 100).to_csv(os.path.join(RES, "table_field_country.csv"), index=False)
    table(df[df.dept.notna()], "dept", 100).to_csv(os.path.join(RES, "table_department.csv"), index=False)
    # tests
    ct = pd.crosstab(df.field, df.P150)
    chi2, p, dof, _ = chi2_contingency(ct)
    tf = table(df, "field")
    nonover = [(a.group, b.group) for _, a in tf.iterrows() for _, b in tf.iterrows()
               if a.group < b.group and (a.P150_hi < b.P150_lo or b.P150_hi < a.P150_lo)]
    m = smf.logit("P150 ~ C(field, Sum) + C(Year)", data=df).fit(disp=0)
    levels = sorted(df.field.unique())
    coef = []
    cov = m.cov_params()
    names = [n for n in m.params.index if n.startswith("C(field, Sum)")]
    for i, lv in enumerate(levels):
        if i < len(names):
            b = m.params[names[i]]; se = np.sqrt(cov.loc[names[i], names[i]])
        else:  # last level = minus sum of others
            b = -m.params[names].sum()
            se = np.sqrt(cov.loc[names, names].values.sum())
        coef.append({"field": lv, "OR_vs_mean": np.exp(b), "lo": np.exp(b - 1.96 * se), "hi": np.exp(b + 1.96 * se)})
    pd.DataFrame(coef).to_csv(os.path.join(RES, "model_field_year_adjusted.csv"), index=False)
    tests = {"n": int(len(df)), "chi2_field_P150": float(chi2), "dof": int(dof), "p": float(p),
             "nonoverlapping_field_pairs_P150": len(nonover),
             "fields_differ_prestated": bool(p < 1e-3 and len(nonover) > 0),
             "n_countries_ge100": int((df.country.value_counts() >= 100).sum()),
             "n_institutions_ge50": int(len(ti)), "share_with_ror": float((df.ror != "no ROR").mean()),
             "share_country_unknown": float((df.country == "unknown").mean())}
    json.dump(tests, open(os.path.join(RES, "tests.json"), "w"), indent=1)
    print(json.dumps(tests, indent=1))
    print(tf[["group", "n", "P150_rate", "P150_lo", "P150_hi", "AU150_rate", "CI150_rate"]].to_string())
