"""Streaming pass over R shards against the Q fingerprint index (FREEZE section 3).
build: python index_r.py build Q_DIR            -> Q_DIR/qindex.npz, Q_DIR/qtok.pkl
pass1: python index_r.py df Q_DIR NPROC         -> Q_DIR/df.npy (R doc frequency of each unique Q fingerprint)
pass2: python index_r.py hits Q_DIR NPROC       -> Q_DIR/hits.npz (r_gid, u) for u with df <= DFMAX; r keys
"""
import glob, io, os, pickle, sys, time
from multiprocessing import Pool
import numpy as np, zstandard
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RDIR = os.path.join(ROOT, "data", "r")
DFMAX = 50


def iter_shard(fn):
    """stream (key, bytes) records without holding the whole decompressed shard in memory."""
    with open(fn, "rb") as fh:
        r = io.BufferedReader(zstandard.ZstdDecompressor().stream_reader(fh), buffer_size=1 << 20)
        while True:
            line = r.readline()
            if not line:
                return
            k, ln = line.decode().rstrip("\n").split("\t")
            ln = int(ln)
            b = r.read(ln)
            while len(b) < ln:
                more = r.read(ln - len(b))
                if not more:
                    break
                b += more
            yield k, b


def read_shard(fn):
    return list(iter_shard(fn))


def build(qdir):
    q = pickle.load(open(os.path.join(qdir, "q.pkl"), "rb"))
    ctl = os.path.join(qdir, "ctl.pkl")
    if os.path.exists(ctl):
        for k, v in pickle.load(open(ctl, "rb")).items():
            q.setdefault(k, v)
    keys = sorted(k for k, v in q.items() if v and not v.get("error") and v["paras"])
    tok = {}
    F, Q, P = [], [], []
    for qi, k in enumerate(keys):
        ids_l, lab_l = [], []
        for lab, t in q[k]["paras"]:
            ids, st = fp.tokens(fp.norm_bytes(t))
            ids_l.append(ids)
            lab_l.append(np.full(len(ids), lab, np.int8))
        ids = np.concatenate(ids_l) if ids_l else np.empty(0, np.uint64)
        lab = np.concatenate(lab_l) if lab_l else np.empty(0, np.int8)
        sh = fp.shingles(ids)
        tok[k] = (ids, lab, sh)
        sel = np.nonzero((sh & np.uint64(7)) == 0)[0]
        F.append(sh[sel]); Q.append(np.full(len(sel), qi, np.int32)); P.append(sel.astype(np.int32))
    F = np.concatenate(F); Q = np.concatenate(Q); P = np.concatenate(P)
    o = np.argsort(F, kind="stable")
    F, Q, P = F[o], Q[o], P[o]
    U, start = np.unique(F, return_index=True)
    np.savez(os.path.join(qdir, "qindex.npz"), U=U, start=start, F=F, Q=Q, P=P, keys=np.array(keys))
    pickle.dump(tok, open(os.path.join(qdir, "qtok.pkl"), "wb"), protocol=5)
    print("Q docs", len(keys), "fps", len(F), "unique", len(U))


_U = None
_DFOK = None


def _init(qdir, mode):
    global _U, _DFOK
    _U = np.load(os.path.join(qdir, "qindex.npz"))["U"]
    if mode == "hits":
        _DFOK = np.load(os.path.join(qdir, "df.npy")) <= DFMAX


def match(text_bytes):
    sh = fp.sampled(fp.shingles(fp.tokens(fp.norm_bytes(text_bytes.decode("utf-8", "ignore")))[0]))
    if not len(sh):
        return np.empty(0, np.int64)
    sh = np.unique(sh)
    pos = np.searchsorted(_U, sh)
    pos[pos >= len(_U)] = 0
    return pos[_U[pos] == sh]


def match_fps(sh):
    if not len(sh):
        return np.empty(0, np.int64)
    pos = np.searchsorted(_U, sh)
    pos[pos >= len(_U)] = 0
    return pos[_U[pos] == sh]


def work(args):
    mode, fns = args
    if os.environ.get("RFP"):
        return work_cached(mode, fns)
    df = np.zeros(len(_U), np.int32) if mode == "df" else None
    hr, hu, keys = [], [], []
    for fn in fns:
        si = int(os.path.basename(fn)[6:11])
        for rank, (k, b) in enumerate(iter_shard(fn)):
            m = match(b)
            if mode == "df":
                df[m] += 1
            else:
                keys.append((si * 5000 + rank, k))
                m = m[_DFOK[m]]
                if len(m):
                    hr.append(np.full(len(m), si * 5000 + rank, np.int64)); hu.append(m)
    if mode == "df":
        nz = np.nonzero(df)[0]
        return (nz, df[nz]), None, None
    return None, (np.concatenate(hr) if hr else np.empty(0, np.int64),
                  np.concatenate(hu) if hu else np.empty(0, np.int64)), keys


def work_cached(mode, fns):
    """identical result to work(), reading cached per-doc unique sampled fingerprints (code/rcache.py)."""
    df = np.zeros(len(_U), np.int32) if mode == "df" else None
    hr, hu, keys = [], [], []
    for fn in fns:
        si = int(os.path.basename(fn)[6:11])
        base = os.path.join(os.path.dirname(RDIR), "rfp", os.path.basename(fn)[:11])
        F = np.load(base + ".fp.npy"); off = np.load(base + ".off.npy"); ks = np.load(base + ".keys.npy")
        # vectorised over the whole shard
        p = np.searchsorted(_U, F); p[p >= len(_U)] = 0
        ok = _U[p] == F
        doc = np.repeat(np.arange(len(ks)), np.diff(off))
        if mode == "df":
            np.add.at(df, p[ok], 1)
        else:
            for rank, k in enumerate(ks):
                keys.append((si * 5000 + rank, str(k)))
            sel = ok.copy()
            sel[ok] = _DFOK[p[ok]]
            if sel.any():
                hr.append(si * 5000 + doc[sel].astype(np.int64)); hu.append(p[sel].astype(np.int64))
    if mode == "df":
        nz = np.nonzero(df)[0]
        return (nz, df[nz]), None, None
    return None, (np.concatenate(hr) if hr else np.empty(0, np.int64),
                  np.concatenate(hu) if hu else np.empty(0, np.int64)), keys


if __name__ == "__main__":
    mode, qdir = sys.argv[1], sys.argv[2]
    if mode == "build":
        build(qdir); sys.exit()
    nproc = int(sys.argv[3])
    fns = sorted(glob.glob(os.path.join(RDIR, "shard_*.zst")))
    if len(sys.argv) > 4:
        fns = fns[:int(sys.argv[4])]
    blocks = [(mode, fns[i::nproc * 16]) for i in range(nproc * 16)]
    t0 = time.time()
    with Pool(nproc, initializer=_init, initargs=(qdir, mode)) as p:
        if mode == "df":
            tot = np.zeros(len(np.load(os.path.join(qdir, "qindex.npz"))["U"]), np.int32)
            for i, ((nz, cnt), _, _) in enumerate(p.imap_unordered(work, blocks)):
                tot[nz] += cnt
                print(i, len(blocks), time.time() - t0, flush=True)
            np.save(os.path.join(qdir, "df.npy"), tot)
        else:
            R, Uu, K = [], [], []
            for i, (_, (r, u), keys) in enumerate(p.imap_unordered(work, blocks)):
                R.append(r); Uu.append(u); K += keys
                print(i, len(blocks), time.time() - t0, flush=True)
            np.savez(os.path.join(qdir, "hits.npz"), r=np.concatenate(R), u=np.concatenate(Uu))
            pickle.dump(dict(K), open(os.path.join(qdir, "rkeys.pkl"), "wb"))
    print("done", len(fns), "shards", time.time() - t0)
