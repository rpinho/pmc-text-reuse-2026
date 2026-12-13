"""A7(vi): phase-2 pair referee for P150v3. 20 flagged papers per field, seed 1213; one pair per paper (largest
v3 coverage, ties by source id). The prompt shows every counted run (longest first, up to ~1,600 Q tokens) as the
Q passage and the R passage it aligns to by exact 8-shingle matches, each with 30 tokens of context, in
NFKC-lowercased text with punctuation kept. Same categories and referee as phase 1.
Usage: referee_q2_v3.py NTHREADS   (prep runs per chunk in a subprocess: referee_q2_v3.py prep C)"""
import gc, json, os, pickle, random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from referee_pairs import ask, ROOT, PRIV, LAB
from rescore_v3 import dedup_paras, qtokens, cov_v3
from index_r import iter_shard, RDIR

PROMPT = """You are a blind, independent referee for a research-integrity study. A text-overlap detector matched
passages in paper Q against an earlier paper R. The detector may be wrong. Judge what this overlap is, using only
what is below. Be careful and conservative: standard technical phrasing, protocol descriptions, attributed
quotations, the same work in two versions, or reuse by overlapping author groups (including name variants) are
NOT plagiarism. If the passages shown do not actually match, say so (OTHER_LEGIT or UNSURE).

Categories (pick exactly one):
- PLAGIARISM_LIKE: substantive text in Q copied from R by different authors, without quotation or clear attribution.
- SELF_OR_GROUP_REUSE: the author lists overlap or are plausibly the same group (name variants, shared lab).
- BOILERPLATE_OR_STANDARD: standard wording (methods protocols, statistical boilerplate, ethics or licence text,
  reporting-guideline text, database/tool descriptions) that many papers share.
- QUOTATION_OR_ATTRIBUTED: the overlap is quoted, or clearly attributed to R (or to a shared source both cite).
- SAME_WORK_OR_NOTICE: same paper in another version, a translation, a correction, retraction or erratum.
- OTHER_LEGIT: legitimate for another reason you state.
- UNSURE: you cannot tell.

Q authors: {qa}
Q date (yyyymm): {qd}
R authors: {ra}
R date (yyyymm): {rd}
Detector found R's DOI/PMID/PMCID in either reference list: {cited}
Matched words counted in Q outside methods sections: {nm}

Aligned passages. Each block shows a Q passage and the R passage it matches word for word (lower-cased, punctuation
kept; >>> <<< marks the matched region, the rest is context; numbers and one-letter words are ignored by the matcher).
{blocks}

Answer with JSON only: {{"verdict": "<CATEGORY>", "confidence": <0-1>, "reason": "<one or two sentences>"}}"""


def spans(paras):
    """global token -> (normalised bytes of its paragraph, start, end, label)"""
    out = []
    for l, t in paras:
        b = fp.norm_bytes(t); ids, st = fp.tokens(b); bb = bytes(b)
        for s in st:
            e = s
            while e < len(bb) and 97 <= bb[e] <= 122:
                e += 1
            out.append((bb, int(s), e, l))
    return out


def show(sp, a, b, ctx=30):
    """text of tokens [a,b) with ctx tokens of context, within one paragraph per side."""
    a0, b0 = max(0, a - ctx), min(len(sp), b + ctx)
    if a0 >= b0:
        return ""
    def seg(i, j):
        if i >= j:
            return ""
        return sp[i][0][sp[i][1]:sp[j - 1][2]].decode("utf-8", "ignore") if sp[i][0] is sp[j - 1][0] else \
            " ".join(sp[k][0][sp[k][1]:sp[k][2]].decode() for k in range(i, j))
    return (seg(a0, a) + " >>>" + seg(a, b) + "<<< " + seg(b, b0)).strip()


def blocks_for(qparas, rtext, U, DF, budget=1600):
    ids, lab, keep, sh = qtokens(qparas)
    rb = fp.norm_bytes(rtext.decode("utf-8", "ignore"))
    rids, _ = fp.tokens(rb)
    rsh = fp.shingles(rids)
    n, runs = cov_v3(ids, lab, keep, sh, np.unique(rsh), U, DF, want_runs=True)
    qsp = spans(qparas)
    rsp = spans([(1, rtext.decode("utf-8", "ignore"))])
    first = {}
    for i, h in enumerate(rsh.tolist()):
        first.setdefault(h, i)
    out, used = [], 0
    for a, b in sorted(runs, key=lambda x: x[0] - x[1]):
        if used >= budget:
            break
        rpos = [first[h] for h in sh[a:max(a + 1, b - 7)].tolist() if h in first]
        if not rpos:
            continue
        ra, rb_ = min(rpos), max(rpos) + 8
        if rb_ - ra > 3 * (b - a) + 40:  # matches scattered across R: show the window around the median hit
            m = int(np.median(rpos)); ra, rb_ = max(0, m - (b - a) // 2), m + (b - a) // 2 + 8
        out.append(f"--- Q [{LAB[int(lab[a])]}]:\n{show(qsp, a, b)}\n--- R:\n{show(rsp, ra, rb_)}")
        used += b - a
    return n, "\n\n".join(out)


def prep_chunk(c, chosen, best):
    D = os.path.join(ROOT, "data", f"q2c{c}")
    want = {x[0] for x in chosen if x[1] == c}
    q = {k: v for k, v in pickle.load(open(os.path.join(D, "q.pkl"), "rb")).items() if k in want and v is not None}
    gc.collect()
    rmeta = pickle.load(open(os.path.join(D, "rmeta.pkl"), "rb"))
    rkeys = {v: k for k, v in pickle.load(open(os.path.join(D, "rkeys.pkl"), "rb")).items()}
    U = np.load(os.path.join(D, "qindex.npz"))["U"]; DF = np.load(os.path.join(D, "df.npy"))
    fmt = lambda au: "; ".join(f"{s} {g}" for s, g, _ in au[:40]) + (f" ... ({len(au)} total)" if len(au) > 40 else "")
    jobs = []
    for k, cc, f in chosen:
        if cc != c:
            continue
        p = best[k]; gid = rkeys[p["r"]]
        rtext = next(b for kk, b in iter_shard(os.path.join(RDIR, f"shard_{gid // 5000:05d}.zst")) if kk == p["r"])
        qm, rm = q[k]["meta"], rmeta[p["r"]]
        n, blocks = blocks_for(dedup_paras(q[k]["paras"]), rtext, U, DF)
        prompt = PROMPT.format(qa=fmt(qm["authors"]), qd=qm["date"], ra=fmt(rm["authors"]), rd=rm["date"],
                               cited=p["cited"], nm=n, blocks=blocks)
        jobs.append((k, p["r"], f, prompt))
    return jobs


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "prep":
    c = int(sys.argv[2])
    chosen, best = pickle.load(open(os.path.join(PRIV, "referee_q2v3_choice.pkl"), "rb"))
    pickle.dump(prep_chunk(c, chosen, best), open(os.path.join(PRIV, f"referee_q2v3_jobs_{c}.pkl"), "wb"))
    sys.exit(0)

if __name__ == "__main__":
    samp = pd.read_csv(os.path.join(ROOT, "data", "q2_sample.csv"))[["s3", "field"]].rename(columns={"s3": "key"})
    out, best = [], {}
    for c in range(20):
        o = pd.read_csv(os.path.join(PRIV, f"q2c{c}_v3_outcomes.csv")); o["chunk"] = c; out.append(o)
        for p in pickle.load(open(os.path.join(PRIV, f"q2c{c}_v3_pairs.pkl"), "rb")):
            if not p["v2_excl_i"] and p["cov_nm_v3"] >= 150:
                b = best.get(p["q"])
                if b is None or (p["cov_nm_v3"], p["r"]) > (b["cov_nm_v3"], b["r"]):
                    best[p["q"]] = p
    out = pd.concat(out); out = out[out.in_Q].merge(samp, on="key")
    flagged = out[out.P150v3 == 1]
    rng = random.Random(1213)
    chosen = []
    for f, s in flagged.groupby("field"):
        ks = sorted(s.key); ch = s.set_index("key").chunk
        chosen += [(k, int(ch.loc[k]), f) for k in rng.sample(ks, min(20, len(ks)))]
    pickle.dump((chosen, {k: best[k] for k, _, _ in chosen}), open(os.path.join(PRIV, "referee_q2v3_choice.pkl"), "wb"))
    del out, flagged, best; gc.collect()
    jobs = []
    for c in sorted({x[1] for x in chosen}):
        fn = os.path.join(PRIV, f"referee_q2v3_jobs_{c}.pkl")
        if not os.path.exists(fn):
            subprocess.run([sys.executable, __file__, "prep", str(c)], check=True)
        jobs += pickle.load(open(fn, "rb"))
    print("referee jobs", len(jobs), flush=True)
    if len(sys.argv) > 2 and sys.argv[2] == "dry":
        print(jobs[0][3][:4000]); sys.exit(0)
    with ThreadPoolExecutor(int(sys.argv[1])) as ex:
        res = list(ex.map(lambda j: ask(j[3]), jobs))
    rows = [{"q": j[0], "r": j[1], "field": j[2], **r} for j, r in zip(jobs, res)]
    pd.DataFrame(rows).to_csv(os.path.join(PRIV, "referee_q2v3.csv"), index=False)
    with open(os.path.join(PRIV, "referee_q2v3_prompts.jsonl"), "w") as fh:
        for j in jobs:
            fh.write(json.dumps({"q": j[0], "r": j[1], "field": j[2], "prompt": j[3]}) + "\n")
    print(pd.Series([r["verdict"] for r in res]).value_counts().to_string())
