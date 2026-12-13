"""Paraphrase arm (FREEZE section 7, amendment A5). Exploratory.
steps:
  rlead NPROC     embed R leads           -> data/para/rlead_emb.npy (float16), rlead_keys.npy
  qlead           embed Q leads           -> data/para/qlead_emb.npy, qlead_keys.npy
  topk            top-10 R per q by cosine -> data/para/topk.npz
  null            tau from 2,000 random same-field (q, r) pairs -> data/para/tau.json
  pairs           paragraph pairs >= tau for (q, top-10 r) -> data/para/para_hits.pkl
"""
import glob, json, os, pickle, random, re, sys, time
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from index_r import read_shard, RDIR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PD = os.path.join(ROOT, "data", "para")
SEP = "=============================="
MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL, device="mps")


def rbody(t):
    p = t.split(SEP)
    b = p[3] if len(p) >= 4 else t
    m = re.search(r"\nReferences\n", b)
    return b[:m.start()] if m else b


def rlead(t):
    p = t.split(SEP)
    return (p[3] if len(p) >= 4 else t).strip()[:1500]


def rparas(t):
    return [" ".join(x.split()) for x in re.split(r"\n\s*\n", rbody(t)) if len(x.split()) >= 40]


def _leads(fn):
    return [(k, rlead(b.decode("utf-8", "ignore"))) for k, b in read_shard(fn)]


def step_rlead(nproc):
    m = model()
    fns = sorted(glob.glob(os.path.join(RDIR, "shard_*.zst")))
    E, K = [], []
    t0 = time.time()
    with Pool(nproc) as p:
        for i, docs in enumerate(p.imap(_leads, fns)):
            K += [k for k, _ in docs]
            E.append(m.encode([t for _, t in docs], batch_size=256, normalize_embeddings=True,
                              convert_to_numpy=True).astype(np.float16))
            if i % 50 == 0:
                print(i, len(fns), time.time() - t0, flush=True)
    np.save(os.path.join(PD, "rlead_emb.npy"), np.concatenate(E))
    np.save(os.path.join(PD, "rlead_keys.npy"), np.array(K))


def qdocs():
    q = pickle.load(open(os.path.join(ROOT, "data", "q", "q.pkl"), "rb"))
    return {k: v for k, v in q.items() if v and not v.get("error") and v["paras"]}


def step_qlead():
    m = model()
    q = qdocs()
    keys = sorted(q)
    txt = [(q[k]["meta"]["title"] + ". " + " ".join(t for l, t in q[k]["paras"] if l == 0))[:1500] for k in keys]
    E = m.encode(txt, batch_size=256, normalize_embeddings=True, convert_to_numpy=True).astype(np.float16)
    np.save(os.path.join(PD, "qlead_emb.npy"), E)
    np.save(os.path.join(PD, "qlead_keys.npy"), np.array(keys))


def topk(QE, RE, k=11, qb=2048, rb=524288):
    import torch
    dev = "mps"
    out_s = np.full((len(QE), k), -9, np.float32)
    out_i = np.zeros((len(QE), k), np.int64)
    for a in range(0, len(QE), qb):
        qt = torch.from_numpy(QE[a:a + qb]).to(dev)
        best_s = torch.full((len(qt), k), -9.0, device=dev)
        best_i = torch.zeros((len(qt), k), dtype=torch.int64, device=dev)
        for b in range(0, len(RE), rb):
            rt = torch.from_numpy(RE[b:b + rb]).to(dev)
            s = (qt @ rt.T).float()
            ts, ti = torch.topk(s, min(k, s.shape[1]), dim=1)
            cs = torch.cat([best_s, ts], 1)
            ci = torch.cat([best_i, ti + b], 1)
            best_s, j = torch.topk(cs, k, dim=1)
            best_i = torch.gather(ci, 1, j)
        out_s[a:a + qb] = best_s.cpu().numpy()
        out_i[a:a + qb] = best_i.cpu().numpy()
    return out_s, out_i


def step_topk():
    QE = np.load(os.path.join(PD, "qlead_emb.npy"))
    RE = np.load(os.path.join(PD, "rlead_emb.npy"))
    qk = np.load(os.path.join(PD, "qlead_keys.npy"))
    rk = np.load(os.path.join(PD, "rlead_keys.npy"))
    s, i = topk(QE, RE)
    qp = np.array([k.split(".")[0] for k in qk])
    rp = np.array([k.split(".")[0] for k in rk])
    keep_s, keep_i = [], []
    for row in range(len(qk)):
        sel = [(ss, ii) for ss, ii in zip(s[row], i[row]) if rp[ii] != qp[row]][:10]
        keep_s.append([x[0] for x in sel]); keep_i.append([x[1] for x in sel])
    np.savez(os.path.join(PD, "topk.npz"), s=np.array(keep_s, dtype=object), i=np.array(keep_i, dtype=object))


def load_r_texts(keys):
    """keys: set of R keys -> dict key -> text (reads only the shards needed)."""
    rkeys = {v: k for k, v in pickle.load(open(os.path.join(ROOT, "data", "q", "rkeys.pkl"), "rb")).items()}
    by = {}
    for k in keys:
        by.setdefault(rkeys[k] // 5000, set()).add(k)
    out = {}
    for sh, ks in sorted(by.items()):
        for k, b in read_shard(os.path.join(RDIR, f"shard_{sh:05d}.zst")):
            if k in ks:
                out[k] = b.decode("utf-8", "ignore")
    return out


def max_para_cos(m, qp, rp):
    if not qp or not rp:
        return np.zeros((0, 0))
    a = m.encode(qp, batch_size=128, normalize_embeddings=True, convert_to_numpy=True)
    b = m.encode(rp, batch_size=128, normalize_embeddings=True, convert_to_numpy=True)
    return a @ b.T


def qparas(q, k):
    return [t for l, t in q[k]["paras"] if l != 2 and len(t.split()) >= 40]


def step_null():
    import pandas as pd
    m = model()
    q = qdocs()
    samp = pd.read_csv(os.path.join(ROOT, "data", "q_sample.csv"))
    fld = dict(zip(samp.s3, samp.field))
    rfield = pickle.load(open(os.path.join(PD, "rfield.pkl"), "rb"))  # R key -> field (A5)
    byf = {}
    for k, f in rfield.items():
        byf.setdefault(f, []).append(k)
    rng = random.Random(1211)
    qs = rng.sample(sorted(k for k in q if k in fld), 2000)
    pairs = [(k, rng.choice(byf[fld[k]])) for k in qs]
    rt = load_r_texts({r for _, r in pairs})
    allc = []
    for k, r in pairs:
        c = max_para_cos(m, qparas(q, k), rparas(rt[r]))
        if c.size:
            allc.append(c.ravel())
    allc = np.concatenate(allc)
    p9999 = float(np.quantile(allc, 0.9999))
    tau = max(0.85, p9999)
    json.dump({"n_pairs": len(pairs), "n_para_pairs": int(len(allc)), "p9999": p9999, "tau": tau,
               "p999": float(np.quantile(allc, 0.999)), "max": float(allc.max())},
              open(os.path.join(PD, "tau.json"), "w"), indent=1)
    print(open(os.path.join(PD, "tau.json")).read())


def step_pairs():
    m = model()
    q = qdocs()
    tau = json.load(open(os.path.join(PD, "tau.json")))["tau"]
    t = np.load(os.path.join(PD, "topk.npz"), allow_pickle=True)
    qk = np.load(os.path.join(PD, "qlead_keys.npy"))
    rk = np.load(os.path.join(PD, "rlead_keys.npy"))
    jobs = [(str(qk[a]), str(rk[i])) for a in range(len(qk)) for i in t["i"][a]]
    hits = []
    t0 = time.time()
    CH = 20000
    for c0 in range(0, len(jobs), CH):
        chunk = jobs[c0:c0 + CH]
        rt = load_r_texts({r for _, r in chunk})
        for k, r in chunk:
            qp, rp = qparas(q, k), rparas(rt.get(r, ""))
            c = max_para_cos(m, qp, rp)
            if not c.size:
                continue
            ii, jj = np.nonzero(c >= tau)
            for a, b in zip(ii, jj):
                hits.append({"q": k, "r": r, "qi": int(a), "ri": int(b), "cos": float(c[a, b]),
                             "qpara": qp[a], "rpara": rp[b]})
        print(c0, len(jobs), len(hits), time.time() - t0, flush=True)
        pickle.dump(hits, open(os.path.join(PD, "para_hits.pkl"), "wb"))


if __name__ == "__main__":
    os.makedirs(PD, exist_ok=True)
    s = sys.argv[1]
    {"rlead": lambda: step_rlead(int(sys.argv[2])), "qlead": step_qlead, "topk": step_topk, "null": step_null,
     "pairs": step_pairs}[s]()
