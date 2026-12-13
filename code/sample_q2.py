"""FREEZE_P2 P2.1: 1,000,000 PMCIDs, Year 2016-2026, in the 2026-12-11 inventory, minus phase-1 Q; seed 1212."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PF = os.environ.get("PF_DIR", "sources")  # holds sources/PMC-ids.csv.gz and data/journals.pkl
sys.argv = sys.argv[:1]
from fields import field_of
lat = {l.split(".")[0]: l.strip() for l in open(os.path.join(ROOT, "data/inventory/latest.txt")) if l.strip()}
df = pd.read_csv(os.path.join(PF, "sources/PMC-ids.csv.gz"), usecols=["Journal Title", "Year", "PMCID"], dtype=str)
df["y"] = pd.to_numeric(df.Year.str[:4], errors="coerce")
df = df[df.y.between(2016, 2026) & df.PMCID.isin(lat.keys())].drop_duplicates("PMCID")
q1 = set(pd.read_csv(os.path.join(ROOT, "data/q_sample.csv")).PMCID)
df = df[~df.PMCID.isin(q1)].sort_values("PMCID")
print("universe", len(df))
s = df.sample(n=1_000_000, random_state=1212)
j = pd.read_pickle(os.path.join(PF, "data/journals.pkl"))
j["field"] = j["mesh"].apply(field_of).fillna("F00 Unclassified")
s = s.merge(j[["Journal Title", "field"]], on="Journal Title", how="left")
s["field"] = s.field.fillna("F00 Unclassified")
s["s3"] = s.PMCID.map(lat)
s[["Journal Title", "y", "PMCID", "field", "s3"]].rename(columns={"y": "Year"}).to_csv(os.path.join(ROOT, "data/q2_sample.csv"), index=False)
print(s.field.value_counts().to_string())
