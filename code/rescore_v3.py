"""A7 / P150v3 (NOTES.md 2026-12-12, after study-referee round 1). P150v2 with two implementation fixes:
 (1) text extraction: a paragraph whose normalised text is contained in an earlier paragraph of the same paper
     is dropped (prep_q visited nested <p> elements whose text the parent already contained);
 (2) A6(ii) mixed support specified: a matched token is removed only if every matched sampled 8-shingle covering it
     has df > 5 (near-unique support wins; tokens between sampled positions are kept, as in A1); a run counts
     if it has >= 12 counted tokens and contains at least one matched sampled shingle with df <= 5.
A6(i) (author/meeting exclusions) and A6(iii) (leak paragraphs) unchanged.
Scope: UN, not same_work, r_earlier pairs with v1 cov_nm >= MINV1 (env, default from NOTES A7).
Usage: QDIR=... PFX=... MINV1=... rescore_v3.py  -> PFX_v3_pairs.pkl, PFX_v3_outcomes.csv"""
import gc, os, pickle, sys
from collections import defaultdict
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from align import runs_from_mask, MINRUN
from index_r import iter_shard, RDIR
from rescore_v2 import LEAK, meetingish

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DF2 = 5


def dedup_paras(paras):
    out, seen = [], []
    for l, t in paras:
        n = " ".join(bytes(fp.norm_bytes(t)).decode("utf-8", "ignore").split())
        if not n or any(n in s for s in seen):
            continue
        seen.append(n); out.append((l, t))
    return out


def qtokens(paras):
    ids_l, lab_l, keep_l = [], [], []
    for l, t in paras:
        ids, _ = fp.tokens(fp.norm_bytes(t))
        drop = bool(LEAK.search(t[:200])) and len(t.split()) < 80
        ids_l.append(ids); lab_l.append(np.full(len(ids), l, np.int8)); keep_l.append(np.full(len(ids), not drop))
    if not ids_l:
        return np.empty(0, np.uint64), np.empty(0, np.int8), np.empty(0, bool), np.empty(0, np.uint64)
    ids = np.concatenate(ids_l)
    return ids, np.concatenate(lab_l), np.concatenate(keep_l), fp.shingles(ids)


def cov_v3(ids, lab, keep, sh, rsh, U, DF, want_runs=False):
    """A7(ii): matched tokens count unless their only matched sampled support is common (df > 5); a run counts
    if it has >= 12 counted tokens and at least one matched sampled shingle with df <= 5."""
    hit = np.isin(sh, rsh)
    tokm = np.zeros(len(ids), bool)
    for j in range(8):
        tokm[j:j + len(hit)] |= hit
    samp = np.nonzero(hit & ((sh & np.uint64(7)) == 0))[0]
    rare = np.zeros(len(ids), bool); common = np.zeros(len(ids), bool); rare_start = np.zeros(len(ids), bool)
    if len(samp):
        pos = np.searchsorted(U, sh[samp]); pos[pos >= len(U)] = 0
        inU = U[pos] == sh[samp]
        isr = inU & (DF[pos] <= DF2)
        isc = inU & (DF[pos] > DF2)
        for s0 in samp[isr]:
            rare[s0:s0 + 8] = True; rare_start[s0] = True
        for s0 in samp[isc]:
            common[s0:s0 + 8] = True
    veto = common & ~rare
    cov = np.zeros(len(ids), bool)
    runs = []
    for a, b in runs_from_mask(tokm):
        seg = tokm[a:b] & ~veto[a:b] & keep[a:b]
        if seg.sum() >= MINRUN and rare_start[a:b].any():
            cov[a:b] |= seg; runs.append((a, b))
    n = int((cov & (lab != 2) & keep).sum())
    return (n, runs) if want_runs else n


if __name__ == "__main__":
    D = os.environ["QDIR"]; PFX = os.environ["PFX"]; MINV1 = int(os.environ.get("MINV1", "100"))
    pairs = pickle.load(open(PFX + "_pairs.pkl", "rb"))
    todo = [p for p in pairs if p.get("cat") == "UN" and not p.get("same_work") and p.get("direction") == "r_earlier"
            and p["cov_nm"] >= MINV1]
    del pairs; gc.collect()
    need = {p["q"] for p in todo}
    print("pairs to rescore", len(todo), flush=True)
    q = {k: v for k, v in pickle.load(open(os.path.join(D, "q.pkl"), "rb")).items() if k in need}
    if os.path.exists(os.path.join(D, "ctl.pkl")):
        for k, v in pickle.load(open(os.path.join(D, "ctl.pkl"), "rb")).items():
            if k in need:
                q.setdefault(k, v)
    gc.collect()
    qt = {k: qtokens(dedup_paras(q[k]["paras"])) for k in need}
    rmeta = pickle.load(open(os.path.join(D, "rmeta.pkl"), "rb"))
    U = np.load(os.path.join(D, "qindex.npz"))["U"]; DF = np.load(os.path.join(D, "df.npy"))
    rk = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
    by = defaultdict(list)
    for p in todo:
        by[rk[p["r"]] // 5000].append(p)
    for sh_i, ps in sorted(by.items()):
        want = {p["r"] for p in ps}
        docs = {k: b for k, b in iter_shard(os.path.join(RDIR, f"shard_{sh_i:05d}.zst")) if k in want}
        for p in ps:
            rm = rmeta.get(p["r"]) or {}
            p["v2_excl_i"] = (len(rm.get("authors", [])) == 0) or meetingish(q[p["q"]]["meta"]) or meetingish(rm)
            rsh = np.unique(fp.shingles(fp.tokens(fp.norm_bytes(docs[p["r"]].decode("utf-8", "ignore")))[0]))
            p["cov_nm_v3"] = cov_v3(*qt[p["q"]], rsh, U, DF)
    pickle.dump(todo, open(PFX + "_v3_pairs.pkl", "wb"))
    o = pd.read_csv(PFX + "_outcomes.csv")
    flag = {p["q"] for p in todo if not p["v2_excl_i"] and p["cov_nm_v3"] >= 150}
    o["P150v3"] = o.key.isin(flag).astype(int)
    o.to_csv(PFX + "_v3_outcomes.csv", index=False)
    Q = o[o.in_Q] if "in_Q" in o else o
    print("P150 v1", int(Q.P150.sum()), " P150v3", int(Q.P150v3.sum()), round(Q.P150v3.mean(), 5), flush=True)
