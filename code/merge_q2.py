"""One 50k Q2 fetch file = one chunk dir: data/q2c{c}/q.pkl (hard link; the per-process memory guard is ~12 GB)."""
import os, pickle, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = int(sys.argv[1])
os.makedirs(os.path.join(ROOT, "data", f"q2c{c}"), exist_ok=True)
dst = os.path.join(ROOT, "data", f"q2c{c}", "q.pkl")
if not os.path.exists(dst):
    os.link(os.path.join(ROOT, "data", "q2", f"q_{c:02d}.pkl"), dst)
print("chunk", c)
