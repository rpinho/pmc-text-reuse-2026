"""A6 / P150v2: rescore pairs under the declared rule (NOTES.md 2026-12-12). All three changes only remove
coverage, so only pairs with v1 cov_nm >= 150 can reach P150v2.
Writes private/pilot_v2_pairs.pkl, private/pilot_v2_outcomes.csv; prints the referee-sample re-score and
C1/C2 recall."""
import json, os, pickle, re, sys
from collections import defaultdict
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from align import runs_from_mask, MINRUN
from index_r import iter_shard, RDIR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DF2 = 5
MEET_T = re.compile(r"abstracts?|proceedings|congress|meeting|symposium|supplement", re.I)
MEET_A = {"meeting-report", "abstract", "supplement", "meeting-abstract", "conference-abstract"}
LEAK = re.compile(r"(this (work|study|research) was (supported|funded)|grant (no|number)|conflicts? of interest|"
                  r"competing interests?|the authors declare|on behalf of|consortium|working group|department of|"
                  r"university|hospital)", re.I)


def para_mask(paras):
    """per-token keep mask (rule iii) and labels, in the same token order as index_r.build."""
    keep, lab = [], []
    for l, t in paras:
        n = len(fp.tokens(fp.norm_bytes(t))[0])
        drop = bool(LEAK.search(t[:200])) and len(t.split()) < 80
        keep.append(np.full(n, not drop)); lab.append(np.full(n, l, np.int8))
    return np.concatenate(keep) if keep else np.zeros(0, bool), np.concatenate(lab) if lab else np.zeros(0, np.int8)


def cov_v2(tok, keep, lab, rtext, U, DF):
    ids, _, sh = tok
    rsh = np.unique(fp.shingles(fp.tokens(fp.norm_bytes(rtext.decode("utf-8", "ignore")))[0]))
    hit = np.isin(sh, rsh)
    tokm = np.zeros(len(ids), bool)
    for j in range(8):
        tokm[j:j + len(hit)] |= hit
    samp = np.nonzero(hit & ((sh & np.uint64(7)) == 0))[0]
    common = np.zeros(len(ids), bool)
    if len(samp):
        pos = np.searchsorted(U, sh[samp]); pos[pos >= len(U)] = 0
        ok = U[pos] == sh[samp]
        bad = samp[ok & (DF[pos] > DF2)]
        for j in range(8):
            common[np.minimum(bad + j, len(ids) - 1)] = True
    cov = np.zeros(len(ids), bool)
    for a, b in runs_from_mask(tokm):
        seg = tokm[a:b] & ~common[a:b] & keep[a:b]
        if seg.sum() >= MINRUN:
            cov[a:b] |= seg
    nm = (lab != 2) & keep
    return int((cov & nm).sum())


def meetingish(m):
    return (m.get("article_type") or "").lower() in MEET_A or bool(MEET_T.search(m.get("title") or ""))


if __name__ == "__main__":
    D = os.environ.get("QDIR", os.path.join(ROOT, "data", "q"))
    PFX = os.environ.get("PFX", os.path.join(ROOT, "private", "pilot"))
    import gc
    pairs = pickle.load(open(PFX + "_pairs.pkl", "rb"))
    todo = [p for p in pairs if p.get("cat") == "UN" and not p.get("same_work") and p["cov_nm"] >= 150]
    del pairs; gc.collect()
    need = {p["q"] for p in todo}
    print("pairs to rescore", len(todo), flush=True)
    q = {k: v for k, v in pickle.load(open(os.path.join(D, "q.pkl"), "rb")).items() if k in need}
    if os.path.exists(os.path.join(D, "ctl.pkl")):
        for k, v in pickle.load(open(os.path.join(D, "ctl.pkl"), "rb")).items():
            if k in need:
                q.setdefault(k, v)
    gc.collect()
    tok = {k: v for k, v in pickle.load(open(os.path.join(D, "qtok.pkl"), "rb")).items() if k in need}
    gc.collect()
    rmeta = pickle.load(open(os.path.join(D, "rmeta.pkl"), "rb"))
    ix = np.load(os.path.join(D, "qindex.npz")); U = ix["U"]; DF = np.load(os.path.join(D, "df.npy"))
    rk = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
    by = defaultdict(list)
    for p in todo:
        by[rk[p["r"]] // 5000].append(p)
    for sh, ps in sorted(by.items()):
        want = {p["r"] for p in ps}
        docs = {k: b for k, b in iter_shard(os.path.join(RDIR, f"shard_{sh:05d}.zst")) if k in want}
        for p in ps:
            rm = rmeta.get(p["r"]) or {}
            qm = q[p["q"]]["meta"]
            p["v2_excl_i"] = (len(rm.get("authors", [])) == 0) or meetingish(qm) or meetingish(rm)
            keep, lab = para_mask(q[p["q"]]["paras"])
            p["cov_nm_v2"] = cov_v2(tok[p["q"]], keep, lab, docs[p["r"]], U, DF)
    pickle.dump(todo, open(PFX + "_v2_pairs.pkl", "wb"))
    o = pd.read_csv(PFX + "_outcomes.csv")
    flag = defaultdict(bool)
    for p in todo:
        if p["direction"] == "r_earlier" and not p["v2_excl_i"] and p["cov_nm_v2"] >= 150:
            flag[p["q"]] = True
    o["P150v2"] = o.key.map(lambda k: int(flag[k]))
    o.to_csv(PFX + "_v2_outcomes.csv", index=False)
    Q = o[o.in_Q]
    print("P150 v1", Q.P150.mean().round(5), Q.P150.sum(), " P150v2", Q.P150v2.mean().round(5), Q.P150v2.sum())
    if "QDIR" in os.environ:
        sys.exit(0)
    # referee sample re-score (in-sample)
    ref = pd.read_csv(os.path.join(ROOT, "private", "referee_pairs.csv"))
    pv = {(p["q"], p["r"]): p for p in todo}
    ref["v2"] = [bool(pv.get((a, b)) and pv[(a, b)]["direction"] == "r_earlier" and not pv[(a, b)]["v2_excl_i"]
                      and pv[(a, b)]["cov_nm_v2"] >= 150) for a, b in zip(ref.q, ref.r)]
    v = ref[ref.verdict != "UNSURE"]
    kept = v[v.v2]
    print("referee sample: kept", len(kept), "of", len(v), "precision v2 (in-sample)",
          round((kept.verdict == "PLAGIARISM_LIKE").mean(), 3), "| PLAGIARISM_LIKE retained",
          int((kept.verdict == "PLAGIARISM_LIKE").sum()), "of", int((v.verdict == "PLAGIARISM_LIKE").sum()))
    print(kept.verdict.value_counts().to_string())
    truth = pickle.load(open(os.path.join(D, "ctl_truth.pkl"), "rb"))
    rw = [k for k, t in truth.items() if t["kind"] == "rw_plag" and k in set(o.key)]
    oo = o.set_index("key")
    print("C2 rw_plag P150 v1", int(oo.loc[rw, "P150"].sum()), "v2", int(oo.loc[rw, "P150v2"].sum()), "of", len(rw))
    json.dump({"precision_v2_in_sample": float((kept.verdict == "PLAGIARISM_LIKE").mean()), "kept": int(len(kept)),
               "P150_v1": float(Q.P150.mean()), "P150_v2": float(Q.P150v2.mean())},
              open(os.path.join(ROOT, "results", "p150v2_summary.json"), "w"), indent=1)
