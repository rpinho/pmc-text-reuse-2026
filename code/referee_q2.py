"""Phase-2 blind referee (FREEZE_P2 P2.3): 20 P150v2-flagged papers per field (incl. F00), seed 1212.
Same prompt and referee as phase 1 (referee_pairs.py). Writes private/referee_q2.csv."""
import gc, os, pickle, random, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from referee_pairs import PROMPT, q_excerpt, r_excerpt, ask, ROOT, PRIV
from index_r import iter_shard, RDIR

def prep_chunk(c, chosen, best):
    D = os.path.join(ROOT, "data", f"q2c{c}")
    want = {x[0] for x in chosen if x[1] == c}
    q = {k: v for k, v in pickle.load(open(os.path.join(D, "q.pkl"), "rb")).items() if k in want and v is not None}
    gc.collect()
    tok = {k: v for k, v in pickle.load(open(os.path.join(D, "qtok.pkl"), "rb")).items() if k in want}
    gc.collect()
    rmeta = pickle.load(open(os.path.join(D, "rmeta.pkl"), "rb"))
    rkeys = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
    jobs = []
    for k, cc, f in chosen:
        if cc != c:
            continue
        p = best[k]; gid = rkeys[p["r"]]
        rtext = next(b for kk, b in iter_shard(os.path.join(RDIR, f"shard_{gid // 5000:05d}.zst")) if kk == p["r"])
        qm, rm = q[k]["meta"], rmeta[p["r"]]
        ids, lab, sh = tok[k]
        qsh = np.concatenate([sh[a:max(a, b - 7)] for a, b in p["spans"]]) if p["spans"] else sh[:0]
        fmt = lambda au: "; ".join(f"{s} {g}" for s, g, _ in au[:25]) + (" ..." if len(au) > 25 else "")
        prompt = PROMPT.format(qa=fmt(qm["authors"]), qd=qm["date"], ra=fmt(rm["authors"]), rd=rm["date"],
                               cited=p["cited"], nm=p["cov_nm_v2"], m=p["cov_m"],
                               qp=q_excerpt(q[k]["paras"], p["spans"]), rp=r_excerpt(rtext, qsh))
        jobs.append((k, p["r"], f, prompt))
    return jobs


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "prep":
    c = int(sys.argv[2])
    chosen, best = pickle.load(open(os.path.join(PRIV, "referee_q2_choice.pkl"), "rb"))
    pickle.dump(prep_chunk(c, chosen, best), open(os.path.join(PRIV, f"referee_q2_jobs_{c}.pkl"), "wb"))
    sys.exit(0)

if __name__ == "__main__":
    import subprocess
    samp = pd.read_csv(os.path.join(ROOT, "data", "q2_sample.csv"))[["s3", "field"]].rename(columns={"s3": "key"})
    out, best = [], {}
    for c in range(20):
        o = pd.read_csv(os.path.join(PRIV, f"q2c{c}_v2_outcomes.csv")); o["chunk"] = c; out.append(o)
        for p in pickle.load(open(os.path.join(PRIV, f"q2c{c}_v2_pairs.pkl"), "rb")):
            if p["direction"] == "r_earlier" and not p["v2_excl_i"] and p["cov_nm_v2"] >= 150:
                if p["q"] not in best or p["cov_nm_v2"] > best[p["q"]]["cov_nm_v2"]:
                    best[p["q"]] = p
    out = pd.concat(out); out = out[out.in_Q].merge(samp, on="key")
    flagged = out[out.P150v2 == 1]
    rng = random.Random(1212)
    chosen = []
    for f, s in flagged.groupby("field"):
        ks = sorted(s.key)
        chosen += [(k, int(s.set_index("key").loc[k, "chunk"]), f) for k in rng.sample(ks, min(20, len(ks)))]
    keep = {x[0] for x in chosen}
    pickle.dump((chosen, {k: v for k, v in best.items() if k in keep}),
                open(os.path.join(PRIV, "referee_q2_choice.pkl"), "wb"))
    del out, flagged, best; gc.collect()
    jobs = []
    for c in sorted({x[1] for x in chosen}):
        fn = os.path.join(PRIV, f"referee_q2_jobs_{c}.pkl")
        if not os.path.exists(fn):
            subprocess.run([sys.executable, __file__, "prep", str(c)], check=True)
        jobs += pickle.load(open(fn, "rb"))
    print("referee jobs", len(jobs), flush=True)
    with ThreadPoolExecutor(int(sys.argv[1])) as ex:
        res = list(ex.map(lambda j: ask(j[3]), jobs))
    rows = [{"q": j[0], "r": j[1], "field": j[2], **r} for j, r in zip(jobs, res)]
    pd.DataFrame(rows).to_csv(os.path.join(PRIV, "referee_q2.csv"), index=False)
    pickle.dump(jobs, open(os.path.join(PRIV, "referee_q2_prompts.pkl"), "wb"))
    print(pd.Series([r["verdict"] for r in res]).value_counts().to_string())
