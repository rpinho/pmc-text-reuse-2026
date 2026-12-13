"""Candidate pairs -> exact alignment -> pair table (FREEZE sections 3-4, amendments A1, A2).
step cand  Q_DIR           -> Q_DIR/cand.npz  (q, r_gid, n_rare) with n_rare >= 4, r != q
step align Q_DIR NPROC     -> Q_DIR/aligned.pkl  per-pair coverage features (+ matched spans for the referee)
"""
import os, pickle, sys, time
from collections import defaultdict
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from index_r import read_shard, iter_shard, DFMAX, RDIR

MINRARE = 4
MINRUN = 12
GAP = 10


def cand(qdir):
    ix = np.load(os.path.join(qdir, "qindex.npz"))
    start, Q = ix["start"], ix["Q"]
    end = np.append(start[1:], len(Q))
    h = np.load(os.path.join(qdir, "hits.npz"))
    r, u = h["r"], h["u"]
    keys = ix["keys"]
    rkeys = pickle.load(open(os.path.join(qdir, "rkeys.pkl"), "rb"))
    # expand u -> q entries
    cnt = end[u] - start[u]
    rr = np.repeat(r, cnt)
    uu = np.repeat(u, cnt)
    off = np.arange(len(rr)) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    qq = Q[np.repeat(start[u], cnt) + off]
    # distinct (q, r, u)
    trip = np.unique(np.stack([qq.astype(np.int64), rr, uu.astype(np.int64)], 1), axis=0)
    pr, n = np.unique(trip[:, :2], axis=0, return_counts=True)
    keep = n >= MINRARE
    pr, n = pr[keep], n[keep]
    qpmc = np.array([k.split(".")[0] for k in keys])
    rpmc = np.array([rkeys[int(g)].split(".")[0] for g in pr[:, 1]])
    notself = qpmc[pr[:, 0]] != rpmc
    pr, n = pr[notself], n[notself]
    np.savez(os.path.join(qdir, "cand.npz"), q=pr[:, 0], r=pr[:, 1], n=n)
    print("hits", len(r), "triples", len(trip), "cand pairs", len(pr), "q with cand", len(np.unique(pr[:, 0])))


_TOK = _DF = _IX = None


def _init(qdir):
    global _TOK, _DF, _IX
    _TOK = {}
    _DF = np.load(os.path.join(qdir, "df.npy"))
    ix = np.load(os.path.join(qdir, "qindex.npz"))
    _IX = (ix["U"], ix["keys"])


def runs_from_mask(mask):
    """merge matched tokens with gaps <= GAP; returns list of (a, b) inclusive-exclusive token spans."""
    idx = np.nonzero(mask)[0]
    if not len(idx):
        return []
    brk = np.nonzero(np.diff(idx) > GAP + 1)[0]
    s = np.r_[idx[0], idx[brk + 1]]
    e = np.r_[idx[brk], idx[-1]] + 1
    return list(zip(s.tolist(), e.tolist()))


def align_pair(qk, rtext):
    ids, lab, sh = _TOK[qk]
    rids, rst = fp.tokens(fp.norm_bytes(rtext.decode("utf-8", "ignore")))
    rsh = fp.shingles(rids)
    if not len(sh) or not len(rsh):
        return None
    rset = np.unique(rsh)
    hit = np.isin(sh, rset)
    tokm = np.zeros(len(ids), bool)
    for j in range(8):
        tokm[j:j + len(hit)] |= hit
    # A1: remove tokens covered by matched sampled shingles with df > DFMAX
    U = _IX[0]
    samp = np.nonzero(hit & ((sh & np.uint64(7)) == 0))[0]
    common = np.zeros(len(ids), bool)
    if len(samp):
        pos = np.searchsorted(U, sh[samp])
        pos[pos >= len(U)] = 0
        ok = U[pos] == sh[samp]
        bad = samp[ok & (_DF[pos] > DFMAX)]
        for j in range(8):
            common[np.minimum(bad + j, len(ids) - 1)] = True
    cov = np.zeros(len(ids), bool)
    spans = []
    for a, b in runs_from_mask(tokm):
        seg = tokm[a:b] & ~common[a:b]
        if seg.sum() >= MINRUN:
            cov[a:b] |= seg
            spans.append((a, b))
    if not cov.any():
        return {"cov_nm": 0, "cov_m": 0, "longest": 0, "frac": 0.0, "spans": []}
    nm = lab != 2
    longest = max((cov[a:b].sum() for a, b in spans), default=0)
    return {"cov_nm": int((cov & nm).sum()), "cov_m": int((cov & ~nm).sum()), "longest": int(longest),
            "frac": float((cov & nm).sum() / max(1, nm.sum())), "spans": spans}


def work(args):
    shard, pairs, tok = args
    _TOK.clear(); _TOK.update(tok)
    want = {gid - shard * 5000 for _, gid, _ in pairs}
    docs = {i: kb for i, kb in enumerate(iter_shard(os.path.join(RDIR, f"shard_{shard:05d}.zst"))) if i in want}
    keys = _IX[1]
    out = []
    for qi, gid, n in pairs:
        rk, rtext = docs[gid - shard * 5000]
        res = align_pair(str(keys[qi]), rtext)
        if res is not None:
            res.update({"q": str(keys[qi]), "r": rk, "n_rare": int(n)})
            out.append(res)
    return out


if __name__ == "__main__":
    step, qdir = sys.argv[1], sys.argv[2]
    if step == "cand":
        cand(qdir); sys.exit()
    c = np.load(os.path.join(qdir, "cand.npz"))
    by = defaultdict(list)
    for qi, gid, n in zip(c["q"], c["r"], c["n"]):
        by[int(gid) // 5000].append((int(qi), int(gid), int(n)))
    t0 = time.time()
    res = []
    tokall = pickle.load(open(os.path.join(qdir, "qtok.pkl"), "rb"))
    keys = np.load(os.path.join(qdir, "qindex.npz"))["keys"]

    def tasks():
        for sh, prs in sorted(by.items()):
            yield sh, prs, {str(keys[qi]): tokall[str(keys[qi])] for qi, _, _ in prs}
    with Pool(int(sys.argv[3]), initializer=_init, initargs=(qdir,), maxtasksperchild=50) as p:
        for i, o in enumerate(p.imap_unordered(work, tasks())):
            res += o
            if i % 100 == 0:
                print(i, len(by), len(res), time.time() - t0, flush=True)
    pickle.dump(res, open(os.path.join(qdir, "aligned.pkl"), "wb"))
    print("aligned pairs", len(res))
