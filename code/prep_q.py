"""Prepare the query set Q (FREEZE sections 1, 2, 4, 6): fetch JATS XML, keep the abstract plus body paragraphs
after the frozen exclusions, label sections, and extract metadata. Also used for r-side metadata of candidates
(parse_meta) and for Retraction Watch control queries.
Usage: prep_q.py IN.csv(with s3 column) OUT_DIR"""
import json, os, re, sys, pickle, time
from concurrent.futures import ThreadPoolExecutor
import requests
from lxml import etree

S = requests.Session()
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=64, max_retries=3))

EXCL_TITLE = re.compile(r"acknowledg|funding|conflict|competing interest|author.{0,3}contribution|data availability|"
                        r"ethic\w*\s+statement|abbreviation|supplementary", re.I)
METH_TITLE = re.compile(r"method|material|experimental (procedure|section|design)|patients and|study design|"
                        r"statistical analys", re.I)
DROP_TAGS = ["table-wrap", "fig", "caption", "disp-quote", "disp-formula", "table-wrap-foot", "fig-group",
             "table-wrap-group", "supplementary-material", "inline-formula"]
QUOTE = re.compile(r"[\"“]([^\"“”]{1,3000}?)[\"”]")


def fetch_xml(key):
    for i in range(5):
        try:
            r = S.get(f"https://pmc-oa-opendata.s3.amazonaws.com/{key}/{key}.xml", timeout=60)
            if r.status_code == 200:
                return r.content
            if r.status_code in (403, 404):
                return None
        except Exception:
            pass
        time.sleep(2 ** i)
    return None


def strip_quotes(t):
    return QUOTE.sub(lambda m: " " if len(m.group(1).split()) >= 3 else m.group(0), t)


def ptext(p):
    p = etree.fromstring(etree.tostring(p))  # copy
    etree.strip_elements(p, *DROP_TAGS, with_tail=False)
    return strip_quotes(" ".join("".join(p.itertext()).split()))


def sec_flags(el):
    meth = excl = False
    a = el
    while a is not None:
        if a.tag == "sec":
            st = (a.get("sec-type") or "").lower()
            t = a.find("title")
            title = " ".join("".join(t.itertext()).split()) if t is not None else ""
            if "method" in st or "material" in st or METH_TITLE.search(title):
                meth = True
            if EXCL_TITLE.search(title) or any(w in st for w in ("ack", "fund", "coi", "supplementary",
                                                                     "data-availability", "author-contrib")):
                excl = True
        if a.tag in ("back", "table-wrap", "fig", "disp-quote", "boxed-text-excluded"):
            excl = True
        a = a.getparent()
    return meth, excl


def txt(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def date_of(front):
    best = None
    for pd in front.iter("pub-date"):
        try:
            y = int(txt(pd.find("year")))
        except ValueError:
            continue
        m = pd.find("month")
        try:
            mo = int(txt(m)) if m is not None else 12
        except ValueError:
            mo = 12
        v = y * 100 + mo
        best = v if best is None or v < best else best
    return best


def norm_name(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


def parse_meta(root):
    art = root if root.tag == "article" else root.find(".//article")
    front = art.find("front")
    am = front.find("article-meta") if front is not None else None
    ids = {}
    for e in (am.findall("article-id") if am is not None else []):
        ids[e.get("pub-id-type")] = (e.text or "").strip()
    authors = []
    affs = {a.get("id"): a for a in (am.iter("aff") if am is not None else [])}
    first_aff = None
    for c in (am.iter("contrib") if am is not None else []):
        if c.get("contrib-type") not in (None, "author"):
            continue
        n = c.find(".//name")
        sur = norm_name(txt(n.find("surname"))) if n is not None else ""
        giv = norm_name(txt(n.find("given-names"))) if n is not None else ""
        orc = ""
        for ci in c.iter("contrib-id"):
            if "orcid" in (ci.get("contrib-id-type") or "") or "orcid" in txt(ci):
                orc = re.sub(r".*orcid.org/", "", txt(ci)).strip()
        if sur:
            authors.append((sur, giv[:1], orc))
        if first_aff is None:
            x = c.find("xref[@ref-type='aff']")
            a = affs.get(x.get("rid")) if x is not None else None
            if a is None:
                a = c.find("aff")
            if a is None and affs:
                a = list(affs.values())[0]
            if a is not None:
                ror = ""
                for ii in a.iter("institution-id"):
                    v = txt(ii)
                    if (ii.get("institution-id-type") or "").lower() == "ror" or "ror.org" in v:
                        ror = re.sub(r".*ror.org/", "", v).strip()
                ac = etree.fromstring(etree.tostring(a))
                etree.strip_elements(ac, "label", "institution-id", with_tail=False)
                first_aff = {"text": txt(ac), "country": txt(a.find(".//country")), "ror": ror}
    refs = set()
    back = art.find("back")
    if back is not None:
        for e in back.iter("pub-id"):
            t = (e.get("pub-id-type") or "").lower()
            v = (e.text or "").strip().lower()
            if t in ("doi", "pmid", "pmcid", "pmc") and v:
                refs.add((t if t != "pmc" else "pmcid", v if t != "pmcid" or v.startswith("pmc") else "pmc" + v))
        for e in back.iter("ext-link"):
            v = (e.get("{http://www.w3.org/1999/xlink}href") or "").lower()
            m = re.search(r"10\.\d{4,9}/\S+", v)
            if m:
                refs.add(("doi", m.group(0).rstrip(".")))
    related = []
    for e in (am.iter("related-article") if am is not None else []):
        related.append((e.get("related-article-type"), (e.get("{http://www.w3.org/1999/xlink}href") or "").lower(),
                        e.get("ext-link-type")))
    tg = am.find(".//article-title") if am is not None else None
    jt = front.find(".//journal-title") if front is not None else None
    return {"article_type": art.get("article-type"), "ids": ids, "title": txt(tg), "journal": txt(jt),
            "date": date_of(am) if am is not None else None, "authors": authors, "first_aff": first_aff,
            "refs": sorted(refs), "related": related}


def parse_text(root):
    art = root if root.tag == "article" else root.find(".//article")
    paras = []  # (label, text): label 0 abstract, 1 other, 2 methods
    am = art.find("front/article-meta")
    if am is not None:
        for ab in am.findall("abstract"):
            if (ab.get("abstract-type") or "") in ("graphical", "teaser", "toc"):
                continue
            for p in ab.iter("p"):
                t = ptext(p)
                if t:
                    paras.append((0, t))
    body = art.find("body")
    if body is not None:
        for p in body.iter("p"):
            meth, excl = sec_flags(p)
            if excl:
                continue
            t = ptext(p)
            if t:
                paras.append((2 if meth else 1, t))
    return paras


def one(key):
    x = fetch_xml(key)
    if x is None:
        return key, None
    try:
        root = etree.fromstring(x, etree.XMLParser(recover=True, huge_tree=True))
        return key, {"key": key, "meta": parse_meta(root), "paras": parse_text(root)}
    except Exception as e:
        return key, {"key": key, "error": repr(e)}


if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv(sys.argv[1])
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    keys = [k for k in df["s3"].astype(str) if k.startswith("PMC")]
    res = {}
    t0 = time.time()
    with ThreadPoolExecutor(48) as ex:
        for i, (k, d) in enumerate(ex.map(one, keys)):
            res[k] = d
            if i % 5000 == 0:
                print(i, time.time() - t0, flush=True)
    pickle.dump(res, open(os.path.join(out, "q.pkl"), "wb"))
    print("done", len(res), sum(v is None for v in res.values()),
          sum(bool(v and v.get("error")) for v in res.values()))
