"""FREEZE_P2 P2.2: ROR name matching for first-author first affiliation. validate on phase-1 papers with
embedded ROR IDs; write results/ror_validation.json. Import match() / build() for phase-2 tables."""
import glob, json, os, pickle, re, sys, unicodedata
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aggregate import iso
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAXW = 20


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def build():
    fn = sorted(glob.glob(os.path.join(ROOT, "sources", "ror", "*ror-data*.json")))
    lab, info = defaultdict(set), {}
    for o in json.load(open(fn[-1])):
        rid = o["id"].rsplit("/", 1)[-1]
        cc = o["locations"][0].get("geonames_details", {}).get("country_code", "") if o.get("locations") else ""
        disp = next((x["value"] for x in o.get("names", []) if "ror_display" in x.get("types", [])), "")
        info[rid] = (disp, cc)
        for x in o.get("names", []):
            t = x.get("types", [])
            if "acronym" in t or not ({"ror_display", "label", "alias"} & set(t)):
                continue
            n = norm(x["value"])
            if len(n) >= 12:
                lab[n].add(rid)
    return dict(lab), info


def match(text, country, lab, info):
    w = norm(text).split()
    best = None
    for i in range(len(w)):
        for j in range(min(len(w), i + MAXW), i, -1):
            s = " ".join(w[i:j])
            if len(s) >= 12 and s in lab and (best is None or len(s) > len(best)):
                best = s
                break
    if best is None:
        return None
    rids = lab[best]
    if len(rids) == 1:
        return next(iter(rids))
    if country:
        c = [r for r in rids if info[r][1] == country]
        if len(c) == 1:
            return c[0]
    return None


if __name__ == "__main__":
    lab, info = build()
    print("labels", len(lab), flush=True)
    q = pickle.load(open(os.path.join(ROOT, "data", "q", "q.pkl"), "rb"))
    tot = hit = cor = 0
    for k, v in q.items():
        fa = v["meta"].get("first_aff") or {}
        rid = fa.get("ror") or ""
        if rid not in info or not fa.get("text"):
            continue
        tot += 1
        m = match(fa["text"], iso(fa.get("country")), lab, info)
        if m:
            hit += 1; cor += (m == rid)
    res = {"papers_with_embedded_ror": tot, "matched": hit, "coverage": hit / tot, "correct": cor,
           "precision": cor / max(hit, 1), "gate_precision_ge_0.90": cor / max(hit, 1) >= 0.90}
    json.dump(res, open(os.path.join(ROOT, "results", "ror_validation.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
