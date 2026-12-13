"""C1 under A7, retrieval-inclusive and implant-specific (response to study-referee round 2).
A planted copy counts as recovered only if (1) the host->donor pair was retrieved by the frozen candidate step
(>= 4 shared sampled fingerprints with df <= 50, i.e. present in aligned.pkl) and (2) the A7 counted mask covers
>= 50% of the IMPLANT's own token positions (A3 bar), with methods not excluded (the implant has no section label).
Also reports the share whose whole-query A7 count against the donor reaches 150, among retrieved pairs.
-> results/c1_planted_v3b.json (aggregate only)."""
import json, os, pickle, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from rescore_v3 import dedup_paras, qtokens, runs_from_mask, MINRUN, DF2
from index_r import iter_shard, RDIR
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "q")
truth = pickle.load(open(os.path.join(D, "ctl_truth.pkl"), "rb"))
ctl = pickle.load(open(os.path.join(D, "ctl.pkl"), "rb"))
U = np.load(os.path.join(D, "qindex.npz"))["U"]; DF = np.load(os.path.join(D, "df.npy"))
rk = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
retrieved = {(p["q"], p["r"]) for p in pickle.load(open(os.path.join(D, "aligned.pkl"), "rb"))}


def cov_mask(ids, keep, sh, rsh):
    """Same rule as rescore_v3.cov_v3, returning the counted-token mask."""
    hit = np.isin(sh, rsh)
    tokm = np.zeros(len(ids), bool)
    for j in range(8):
        tokm[j:j + len(hit)] |= hit
    samp = np.nonzero(hit & ((sh & np.uint64(7)) == 0))[0]
    rare = np.zeros(len(ids), bool); common = np.zeros(len(ids), bool); rs = np.zeros(len(ids), bool)
    if len(samp):
        pos = np.searchsorted(U, sh[samp]); pos[pos >= len(U)] = 0
        inU = U[pos] == sh[samp]
        for s0 in samp[inU & (DF[pos] <= DF2)]:
            rare[s0:s0 + 8] = True; rs[s0] = True
        for s0 in samp[inU & (DF[pos] > DF2)]:
            common[s0:s0 + 8] = True
    veto = common & ~rare
    cov = np.zeros(len(ids), bool)
    for a, b in runs_from_mask(tokm):
        seg = tokm[a:b] & ~veto[a:b] & keep[a:b]
        if seg.sum() >= MINRUN and rs[a:b].any():
            cov[a:b] |= seg
    return cov


def locate(ids, imp):
    """Start of the implant's token sequence in the host token stream (exact), else -1."""
    n = len(imp)
    for i in np.nonzero(ids == imp[0])[0]:
        if i + n <= len(ids) and np.array_equal(ids[i:i + n], imp):
            return int(i)
    return -1


pl = {k: t for k, t in truth.items() if t["kind"] == "planted"}
by = defaultdict(list)
for k, t in pl.items():
    by[rk[t["donor"]] // 5000].append(k)
rows = []
for s, ks in sorted(by.items()):
    want = {pl[k]["donor"] for k in ks}
    docs = {a: b for a, b in iter_shard(os.path.join(RDIR, f"shard_{s:05d}.zst")) if a in want}
    for k in ks:
        t = pl[k]
        ids, lab, keep, sh = qtokens(dedup_paras(ctl[k]["paras"]))
        imp = fp.tokens(fp.norm_bytes(t["passage"]))[0]
        st = locate(ids, imp)
        rsh = np.unique(fp.shingles(fp.tokens(fp.norm_bytes(docs[t["donor"]].decode("utf-8", "ignore")))[0]))
        cov = cov_mask(ids, keep, sh, rsh)
        ret = (k, t["donor"]) in retrieved
        icov = int(cov[st:st + len(imp)].sum()) if st >= 0 else -1
        rows.append(dict(g="edited" if t["edited"] else "verbatim", ret=ret, ntok=len(imp), located=st >= 0,
                         icov=icov, whole=int(cov.sum())))
out = {}
for g in ("verbatim", "edited"):
    r = [x for x in rows if x["g"] == g]
    rec = [x["ret"] and x["located"] and x["icov"] >= 0.5 * x["ntok"] for x in r]
    out[g] = {"n": len(r), "retrieved": sum(x["ret"] for x in r), "implant_located": sum(x["located"] for x in r),
              "recovered_retrieval_and_implant_A3": int(sum(rec)), "rate": sum(rec) / len(r),
              "median_implant_tokens": float(np.median([x["ntok"] for x in r])),
              "implant_tokens_ge_150": sum(x["ntok"] >= 150 for x in r),
              "median_implant_cov_frac_located": float(np.median([x["icov"] / x["ntok"] for x in r if x["located"]])),
              "retrieved_and_whole_query_count_ge_150": sum(x["ret"] and x["whole"] >= 150 for x in r)}
out["bars_A3"] = {"verbatim": 0.95, "edited": 0.80}
out["pass"] = out["verbatim"]["rate"] >= 0.95 and out["edited"]["rate"] >= 0.80
json.dump(out, open(os.path.join(ROOT, "results", "c1_planted_v3b.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
