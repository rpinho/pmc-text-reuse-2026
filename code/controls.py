"""Control queries C1 (planted verbatim / 10% edits) and C2 (Retraction Watch), built BEFORE the R pass so that
they are part of the Q index. Writes data/q/ctl.pkl (same structure as q.pkl) and data/q/ctl_truth.pkl.
FREEZE section 8, amendment A3."""
import gzip, os, pickle, random, re, sys
from concurrent.futures import ThreadPoolExecutor
import pandas as pd, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_q

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = requests.Session()
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=48, max_retries=3))
SEP = "=============================="


def get_txt(k):
    try:
        r = S.get(f"https://pmc-oa-opendata.s3.amazonaws.com/{k}/{k}.txt", timeout=60)
        return k, r.text if r.status_code == 200 else None
    except Exception:
        return k, None


def body(t):
    parts = t.split(SEP)
    b = parts[3] if len(parts) >= 4 else t
    m = re.search(r"\nReferences\n", b)
    return b[:m.start()] if m else b


def planted(rng, latest):
    keys = rng.sample(latest, 1500)
    with ThreadPoolExecutor(48) as ex:
        txt = dict(ex.map(get_txt, keys))
    pool = [(k, body(t)) for k, t in txt.items() if t and len(body(t).split()) >= 1500]
    rng.shuffle(pool)
    ctl, truth = {}, {}
    for i in range(300):
        (bk, bt), (dk, dt) = pool[2 * i], pool[2 * i + 1]
        dw = dt.split()
        s0 = int(len(dw) * 0.4)
        passage = dw[s0:s0 + 150]
        edited = i >= 150
        if edited:
            vocab = [w for w in bt.split() if w.isalpha() and len(w) > 3]
            for j in rng.sample(range(150), 15):
                passage[j] = rng.choice(vocab)
        bw = bt.split()
        cut = len(bw) // 2
        paras = [(1, " ".join(bw[:cut])), (1, " ".join(passage)), (1, " ".join(bw[cut:]))]
        key = f"{bk.split('.')[0]}.p{i}"
        ctl[key] = {"key": key, "meta": None, "paras": paras}
        truth[key] = {"kind": "planted", "donor": dk, "edited": edited, "passage": " ".join(passage)}
    return ctl, truth


def rw(latest):
    d = pd.read_csv(os.path.join(ROOT, "sources", "retraction_watch.csv"), encoding="latin-1", low_memory=False)
    d = d[d.RetractionNature == "Retraction"]
    r = d.Reason.fillna("")
    plag = r.str.contains("Plagiarism of Text", regex=False) | r.str.contains("Plagiarism of/in Article", regex=False)
    dup = r.str.contains("Duplication of/in Article", regex=False) | r.str.contains("Duplication of Text", regex=False)
    ids = pd.read_csv(os.path.join(os.environ.get("PF_DIR", "sources"), "PMC-ids.csv.gz"),
                      usecols=["DOI", "PMCID", "PMID"], low_memory=False)
    ids["doi"] = ids.DOI.astype(str).str.lower()
    doi2pmc = dict(zip(ids.doi, ids.PMCID))
    lat = {k.split(".")[0]: k for k in latest}
    want = {}
    for lab, sel in (("rw_plag", plag), ("rw_dup", dup & ~plag)):
        for doi in d[sel].OriginalPaperDOI.astype(str).str.lower():
            p = doi2pmc.get(doi)
            if p and p in lat:
                want[lat[p]] = lab
    print("RW in PMC:", pd.Series(list(want.values())).value_counts().to_dict(), flush=True)
    ctl, truth = {}, {}
    with ThreadPoolExecutor(48) as ex:
        for k, v in ex.map(prep_q.one, list(want)):
            if v and not v.get("error") and v["paras"]:
                ctl[k] = v
                truth[k] = {"kind": want[k]}
    return ctl, truth


if __name__ == "__main__":
    rng = random.Random(1211)
    latest = [l.strip() for l in open(os.path.join(ROOT, "data", "inventory", "latest.txt")) if l.strip()]
    latest.sort()
    c1, t1 = planted(rng, latest)
    c2, t2 = rw(latest)
    c1.update(c2); t1.update(t2)
    pickle.dump(c1, open(os.path.join(ROOT, "data", "q", "ctl.pkl"), "wb"))
    pickle.dump(t1, open(os.path.join(ROOT, "data", "q", "ctl_truth.pkl"), "wb"))
    print("controls", pd.Series([v["kind"] for v in t1.values()]).value_counts().to_dict())
