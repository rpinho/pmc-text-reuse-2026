"""Stratified pilot sample (FREEZE.txt section 2). Writes data/sample.csv."""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests

PER_FIELD = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
RULES = [
    ("F01 Multidisciplinary", ["Science", "Natural Science Disciplines"]),
    ("F02 Oncology", ["Neoplasms", "Medical Oncology"]),
    ("F03 Neuroscience & Psychology", ["Neurosciences", "Neurology", "Nervous System Diseases", "Brain", "Psychiatry",
                                       "Mental Disorders", "Psychology", "Behavioral Sciences", "Cognitive Science"]),
    ("F04 Cardiovascular & Metabolic", ["Cardiovascular Diseases", "Cardiology", "Endocrinology",
                                        "Endocrine System Diseases", "Diabetes Mellitus"]),
    ("F05 Microbiology, Infection & Immunology", ["Microbiology", "Microbiological Phenomena", "Communicable Diseases",
                                                  "Infections", "Immune System Diseases", "Immune System Phenomena",
                                                  "Allergy and Immunology"]),
    ("F06 Molecular & Cell Biology, Genetics", ["Molecular Biology", "Cell Biology", "Biochemistry", "Genetics",
                                                "Genomics", "Computational Biology", "Cells", "Genetic Phenomena"]),
    ("F07 Chemistry, Materials & Engineering", ["CHEMISTRY*", "Nanotechnology", "Biomedical Engineering",
                                                "Biomimetic Materials", "Biosensing Techniques", "Engineering",
                                                "Technology", "Physics", "Biotechnology"]),
    ("F08 Ecology, Environment, Agriculture & Food", ["Ecology", "Environment", "Environmental Pollution",
                                                      "Plant Physiological Phenomena", "Botany", "Agriculture", "Food",
                                                      "Food Technology", "Veterinary Medicine", "Nutritional Sciences"]),
    ("F09 Public Health & Health Services", ["Public Health", "Epidemiology", "Environmental Health",
                                             "Delivery of Health Care", "Global Health", "Health Services", "Nursing"]),
    ("F10 Clinical Medicine (other)", ["Medicine", "Clinical Medicine", "Surgical Procedures, Operative",
                                       "General Surgery", "Orthopedics", "Sports Medicine", "Ophthalmology",
                                       "Pediatrics", "Critical Care", "Gastroenterology", "Dentistry", "Radiology",
                                       "Diagnostic Imaging", "Rehabilitation", "Pharmacology"]),
]


def field_of(mesh):
    if not isinstance(mesh, list):
        return None
    for name, terms in RULES:
        for t in terms:
            if (t == "CHEMISTRY*" and any(m.startswith("Chemistry") for m in mesh)) or t in mesh:
                return name
    return None


S = requests.Session()
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=64))


def oa_version(pmcid):
    for _ in range(3):
        try:
            r = S.get("https://pmc-oa-opendata.s3.amazonaws.com/",
                      params={"list-type": "2", "prefix": f"metadata/{pmcid}."}, timeout=30)
            keys = re.findall(r"<Key>metadata/(PMC\d+\.\d+)\.json</Key>", r.text)
            if not keys:
                return None
            return sorted(keys, key=lambda k: int(k.split(".")[1]))[-1]
        except Exception:
            continue
    return "ERR"


def main():
    j = pd.read_pickle("data/journals.pkl")
    j["field"] = j["mesh"].apply(field_of)
    df = pd.read_csv("sources/PMC-ids.csv.gz", dtype=str,
                     usecols=["Journal Title", "Year", "DOI", "PMCID", "Release Date"])
    df = df[df["Year"].fillna("0").str[:4].astype(int).between(2016, 2026)]
    df = df.merge(j[["Journal Title", "field"]], on="Journal Title", how="left")
    df = df[df["field"].notna()]
    print(df["field"].value_counts().sort_index())
    out = []
    for f, g in df.groupby("field"):
        g = g.iloc[np.random.default_rng(1211).permutation(len(g))]
        got, pos = [], 0
        while len(got) < PER_FIELD and pos < len(g):
            chunk = g.iloc[pos:pos + 2 * (PER_FIELD - len(got)) + 200]; pos += len(chunk)
            with ThreadPoolExecutor(48) as ex:
                vers = list(ex.map(oa_version, chunk["PMCID"]))
            chunk = chunk.assign(s3=vers)
            got.extend(chunk[chunk["s3"].notna() & (chunk["s3"] != "ERR")].to_dict("records"))
        got = got[:PER_FIELD]
        print(f, "taken", len(got), "of", pos, "checked", flush=True)
        out.extend(got)
    pd.DataFrame(out).to_csv("data/sample.csv", index=False)


if __name__ == "__main__":
    main()
