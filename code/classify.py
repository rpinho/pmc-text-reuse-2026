"""Pair metadata, categories and paper-level outcomes (FREEZE sections 4-5, amendment A2).
Usage: classify.py Q_DIR OUT_PREFIX     (writes OUT_PREFIX_pairs.pkl and OUT_PREFIX_outcomes.csv; private)"""
import os, pickle, re, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_q

NOTICE = {"correction", "retraction", "expression-of-concern", "addendum", "reply", "partial-retraction",
          "removal", "retraction-forum", "corrected-article", "retracted-article", "update", "erratum"}


def reach(p):  # A2
    return p["cov_nm"] >= 50 or p["cov_nm"] + p["cov_m"] >= 150 or p["frac"] >= 0.20


def idset(meta):
    ids = meta["ids"]
    s = set()
    if ids.get("doi"):
        s.add(("doi", ids["doi"].lower()))
    if ids.get("pmid"):
        s.add(("pmid", ids["pmid"]))
    for k in ("pmcid", "pmc", "pmcaid"):
        v = ids.get(k)
        if v and re.fullmatch(r"(?:PMC)?\d+", v):
            s.add(("pmcid", "pmc" + v.lower().replace("pmc", "")))
    return s


def ntitle(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def related_hit(ma, idb):
    for typ, href, _ in ma.get("related", []):
        for t, v in idb:
            if v and v in href:
                return True
    return False


def classify(qm, rm):
    ida, idb = idset(qm), idset(rm)
    same = bool(ida & idb) or (ntitle(qm["title"]) and ntitle(qm["title"]) == ntitle(rm["title"])) \
        or (qm.get("article_type") in NOTICE) or (rm.get("article_type") in NOTICE) \
        or related_hit(qm, idb) or related_hit(rm, ida)
    aa = {(s, g) for s, g, _ in qm["authors"]}
    ab = {(s, g) for s, g, _ in rm["authors"]}
    oa = {o for _, _, o in qm["authors"] if o}
    ob = {o for _, _, o in rm["authors"] if o}
    common = bool(aa & ab) or bool(oa & ob)
    ra = {tuple(x) for x in qm["refs"]}
    rb = {tuple(x) for x in rm["refs"]}
    cited = bool(ra & idb) or bool(rb & ida)
    dq, dr = qm.get("date"), rm.get("date")
    if dq is None or dr is None:
        direction = "unknown"
    elif dr < dq:
        direction = "r_earlier"
    elif dr == dq:
        direction = "ambiguous"
    else:
        direction = "q_earlier"
    cat = "AU" if common else ("CI" if cited else "UN")
    return {"same_work": same, "common_author": common, "cited": cited, "direction": direction, "cat": cat}


def outcomes(qkeys, pairs):
    rows = {k: {"key": k} for k in qkeys}
    names = ["P50", "P150", "P300", "PFRAC", "P150_amb", "P150_meth", "CI150", "AU150", "DUP"]
    for k in rows:
        for n in names:
            rows[k][n] = 0
    for p in pairs:
        if p.get("same_work") or p.get("cat") in (None, "NOMETA"):
            continue
        o = rows[p["q"]]
        cat, d, nm, allw, fr = p["cat"], p["direction"], p["cov_nm"], p["cov_nm"] + p["cov_m"], p["frac"]
        if cat == "UN":
            if d == "r_earlier":
                o["P50"] |= nm >= 50; o["P150"] |= nm >= 150; o["P300"] |= nm >= 300
                o["PFRAC"] |= fr >= 0.20; o["P150_meth"] |= allw >= 150
            if d in ("r_earlier", "ambiguous"):
                o["P150_amb"] |= nm >= 150
        if cat == "CI" and d == "r_earlier":
            o["CI150"] |= nm >= 150
        if cat == "AU":
            o["AU150"] |= nm >= 150
            o["DUP"] |= fr >= 0.50
    return pd.DataFrame(list(rows.values()))


if __name__ == "__main__":
    qdir, outp = sys.argv[1], sys.argv[2]
    q = pickle.load(open(os.path.join(qdir, "q.pkl"), "rb"))
    qmain = set(k for k, v in q.items() if v and not v.get("error") and v["paras"])
    if os.path.exists(os.path.join(qdir, "ctl.pkl")):
        for k, v in pickle.load(open(os.path.join(qdir, "ctl.pkl"), "rb")).items():
            q.setdefault(k, v)
    al = pickle.load(open(os.path.join(qdir, "aligned.pkl"), "rb"))
    pairs = [p for p in al if reach(p) and q.get(p["q"]) and q[p["q"]].get("meta")]
    rk = sorted({p["r"] for p in pairs})
    print("aligned", len(al), "reach", len(pairs), "r docs to fetch", len(rk), flush=True)
    cache_fn = os.path.join(qdir, "rmeta.pkl")
    rmeta = pickle.load(open(cache_fn, "rb")) if os.path.exists(cache_fn) else {}
    todo = [k for k in rk if k not in rmeta]
    with ThreadPoolExecutor(48) as ex:
        for i, (k, d) in enumerate(ex.map(prep_q.one, todo)):
            rmeta[k] = d["meta"] if d and not d.get("error") else None
            if i % 5000 == 0:
                print("rmeta", i, len(todo), flush=True)
    pickle.dump(rmeta, open(cache_fn, "wb"))
    for p in pairs:
        qm = q[p["q"]]["meta"]
        rm = rmeta.get(p["r"])
        if rm is None:
            p["cat"] = "NOMETA"
            continue
        p.update(classify(qm, rm))
    qkeys = [k for k, v in q.items() if v and not v.get("error") and v["paras"] and v.get("meta")]
    out = outcomes(qkeys, pairs)
    out["in_Q"] = out.key.isin(qmain)
    pickle.dump(pairs, open(outp + "_pairs.pkl", "wb"))
    out.to_csv(outp + "_outcomes.csv", index=False)
    print(out[out.in_Q].drop(columns=["key", "in_Q"]).mean().round(4).to_string())
    print(pd.Series([p.get("cat") for p in pairs]).value_counts().to_string())
