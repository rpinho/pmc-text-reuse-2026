"""A5: R key -> field (same journal-MeSH rules as Q) for the tau null. Writes data/para/rfield.pkl."""
import os, pickle, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PF = os.environ.get("PF_DIR", "sources")  # holds sources/PMC-ids.csv.gz and data/journals.pkl
sys.argv = [sys.argv[0]]
from fields import field_of
j = pd.read_pickle(os.path.join(PF, "data", "journals.pkl"))
j["field"] = j["mesh"].apply(field_of)
df = pd.read_csv(os.path.join(PF, "sources", "PMC-ids.csv.gz"), usecols=["Journal Title", "PMCID"], dtype=str)
df = df.merge(j[["Journal Title", "field"]], on="Journal Title").dropna(subset=["field"])
lat = {l.split(".")[0]: l.strip() for l in open(os.path.join(ROOT, "data", "inventory", "latest.txt")) if l.strip()}
out = {lat[p]: f for p, f in zip(df.PMCID, df.field) if p in lat}
pickle.dump(out, open(os.path.join(ROOT, "data", "para", "rfield.pkl"), "wb"))
print(len(out), pd.Series(list(out.values())).value_counts().to_dict())
