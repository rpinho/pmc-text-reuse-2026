"""C3/C4 blind pair referee (FREEZE section 8). Private outputs only.
Sample: 20 P150-flagged Q papers per field (all if fewer), seed 1211; one pair per paper (most covered words).
The referee sees both matched passages with ~200 words of context, both author lists, both dates, the citation
flag and section labels. It does not see field, journal, country or institution.
Usage: referee_pairs.py PAIRS.pkl OUTCOMES.csv NPROC"""
import json, os, pickle, random, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from index_r import read_shard, RDIR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV = os.path.join(ROOT, "private")
VERDICTS = ["PLAGIARISM_LIKE", "SELF_OR_GROUP_REUSE", "BOILERPLATE_OR_STANDARD", "QUOTATION_OR_ATTRIBUTED",
            "SAME_WORK_OR_NOTICE", "OTHER_LEGIT", "UNSURE"]
LAB = {0: "abstract", 1: "main text", 2: "methods"}

PROMPT = """You are a blind, independent referee for a research-integrity study. A text-overlap detector matched
passages in paper Q against an earlier paper R. Judge what this overlap is, using only what is below. Be careful
and conservative: standard technical phrasing, protocol descriptions, attributed quotations, the same work in two
versions, or reuse by overlapping author groups (including name variants) are NOT plagiarism.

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
Detector says Q cites R: {cited}
Covered words in Q (outside methods / in methods): {nm} / {m}

Matched passages (Q side, lower-cased, with context; >>> <<< marks the matched span; section label in brackets):
{qp}

R side (lower-cased text around the first matched region):
{rp}

Answer with JSON only: {{"verdict": "<CATEGORY>", "confidence": <0-1>, "reason": "<one or two sentences>"}}"""


def q_text_tokens(paras):
    """global token index -> (para text normalized, byte start, byte end, label)."""
    out = []
    for lab, t in paras:
        b = fp.norm_bytes(t)
        ids, st = fp.tokens(b)
        s = bytes(b).decode("utf-8", "ignore")
        bb = bytes(b)
        for i in range(len(ids)):
            j = st[i]
            e = j
            while e < len(bb) and 97 <= bb[e] <= 122:
                e += 1
            out.append((bb, j, e, lab))
    return out


def q_excerpt(paras, spans, budget=900):
    toks = q_text_tokens(paras)
    chunks = []
    for a, b in sorted(spans, key=lambda x: x[0] - x[1])[:3]:
        a2, b2 = max(0, a - 40), min(len(toks), b + 40)
        words = []
        for i in range(a2, b2):
            bb, s, e, lab = toks[i]
            w = bb[s:e].decode()
            if i == a:
                w = ">>> " + w
            if i == b - 1:
                w = w + " <<<"
            words.append(w)
        chunks.append(f"[{LAB[toks[a][3]]}] " + " ".join(words[:budget]))
    return "\n...\n".join(chunks)


def r_excerpt(rtext, qsh):
    b = fp.norm_bytes(rtext.decode("utf-8", "ignore"))
    ids, st = fp.tokens(b)
    sh = fp.shingles(ids)
    hit = np.nonzero(np.isin(sh, qsh))[0]
    if not len(hit):
        return "(not located)"
    a = hit[0]
    bb = bytes(b)
    lo = st[max(0, a - 40)]
    hi = st[min(len(st) - 1, a + 300)]
    return bb[lo:hi].decode("utf-8", "ignore")


def ask(prompt):
    for _ in range(2):
        try:
            r = subprocess.run(["clean-room", "--", "claude", "-p", "--model", "claude-opus-5-5"], input=prompt,
                               capture_output=True, text=True, timeout=900)
            m = re.search(r"\{.*\}", r.stdout, re.S)
            if m:
                d = json.loads(m.group(0))
                if d.get("verdict") in VERDICTS:
                    return d
        except Exception as e:
            err = repr(e)
    return {"verdict": "UNSURE", "confidence": 0, "reason": "referee call failed"}


if __name__ == "__main__":
    pairs = pickle.load(open(sys.argv[1], "rb"))
    out = pd.read_csv(sys.argv[2])
    samp = pd.read_csv(os.path.join(ROOT, "data", "q_sample.csv"))
    out = out[out.in_Q].merge(samp[["s3", "field"]].rename(columns={"s3": "key"}), on="key")
    flagged = out[out.P150 == 1]
    rng = random.Random(1211)
    chosen = []
    for f, s in flagged.groupby("field"):
        ks = sorted(s.key)
        chosen += rng.sample(ks, min(20, len(ks)))
    q = pickle.load(open(os.path.join(ROOT, "data", "q", "q.pkl"), "rb"))
    rmeta = pickle.load(open(os.path.join(ROOT, "data", "q", "rmeta.pkl"), "rb"))
    tok = pickle.load(open(os.path.join(ROOT, "data", "q", "qtok.pkl"), "rb"))
    rkeys = {v: k for k, v in pickle.load(open(os.path.join(ROOT, "data", "q", "rkeys.pkl"), "rb")).items()}
    jobs = []
    for k in chosen:
        cands = [p for p in pairs if p["q"] == k and p.get("cat") == "UN" and p["direction"] == "r_earlier"
                 and not p.get("same_work") and p["cov_nm"] >= 150]
        p = max(cands, key=lambda p: p["cov_nm"])
        gid = rkeys[p["r"]]
        rtext = dict(read_shard(os.path.join(RDIR, f"shard_{gid // 5000:05d}.zst")))[p["r"]]
        qm, rm = q[k]["meta"], rmeta[p["r"]]
        ids, lab, sh = tok[k]
        qsh = np.concatenate([sh[a:max(a, b - 7)] for a, b in p["spans"]]) if p["spans"] else sh[:0]
        fmt = lambda au: "; ".join(f"{s} {g}" for s, g, _ in au[:25]) + (" ..." if len(au) > 25 else "")
        prompt = PROMPT.format(qa=fmt(qm["authors"]), qd=qm["date"], ra=fmt(rm["authors"]), rd=rm["date"],
                               cited=p["cited"], nm=p["cov_nm"], m=p["cov_m"],
                               qp=q_excerpt(q[k]["paras"], p["spans"]), rp=r_excerpt(rtext, qsh))
        jobs.append((k, p["r"], prompt))
    print("referee jobs", len(jobs), flush=True)
    with ThreadPoolExecutor(int(sys.argv[3])) as ex:
        res = list(ex.map(lambda j: ask(j[2]), jobs))
    rows = [{"q": j[0], "r": j[1], **r} for j, r in zip(jobs, res)]
    pd.DataFrame(rows).to_csv(os.path.join(PRIV, "referee_pairs.csv"), index=False)
    pickle.dump(jobs, open(os.path.join(PRIV, "referee_prompts.pkl"), "wb"))
    print(pd.Series([r["verdict"] for r in res]).value_counts().to_string())
