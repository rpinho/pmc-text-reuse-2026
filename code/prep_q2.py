"""Fetch and prepare Q2 in resumable 50k chunks: data/q2/q_XX.pkl (same record format as prep_q)."""
import os, pickle, sys, time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep_q
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "q2")
os.makedirs(OUT, exist_ok=True)
keys = pd.read_csv(os.path.join(ROOT, "data", "q2_sample.csv")).s3.astype(str).tolist()
CH = 50000
t0 = time.time()
for c in range(0, len(keys), CH):
    fn = os.path.join(OUT, f"q_{c // CH:02d}.pkl")
    if os.path.exists(fn):
        continue
    with ThreadPoolExecutor(48) as ex:
        res = dict(ex.map(prep_q.one, keys[c:c + CH]))
    pickle.dump(res, open(fn + ".tmp", "wb"))
    os.rename(fn + ".tmp", fn)
    print(time.strftime("%H:%M:%S"), "chunk", c // CH, "missing", sum(v is None for v in res.values()),
          "elapsed", round(time.time() - t0), flush=True)
open(os.path.join(OUT, "DONE"), "w").write(time.ctime())
