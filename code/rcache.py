"""Cache, per R shard, each doc's unique sampled 8-shingle fingerprints (exactly what index_r.match computes
before lookup): data/rfp/shard_XXXXX.fp.npy (uint64, concatenated) and .off.npy (int64 offsets, len n+1)
and .keys.npy. Reused by every Q2 chunk; does not change any result."""
import glob, os, sys, time
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
from index_r import iter_shard, RDIR
OUT = os.path.join(os.path.dirname(RDIR), "rfp")


def one(fn):
    base = os.path.join(OUT, os.path.basename(fn)[:11])
    if os.path.exists(base + ".keys.npy"):
        return 0
    F, off, keys = [], [0], []
    for k, b in iter_shard(fn):
        sh = fp.sampled(fp.shingles(fp.tokens(fp.norm_bytes(b.decode("utf-8", "ignore")))[0]))
        sh = np.unique(sh)
        F.append(sh); off.append(off[-1] + len(sh)); keys.append(k)
    np.save(base + ".fp.npy", np.concatenate(F) if F else np.empty(0, np.uint64))
    np.save(base + ".off.npy", np.array(off, np.int64))
    np.save(base + ".keys.npy", np.array(keys))  # written last = completion marker
    return 1


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fns = sorted(glob.glob(os.path.join(RDIR, "shard_*.zst")))
    t0 = time.time()
    with Pool(int(sys.argv[1])) as p:
        for i, _ in enumerate(p.imap_unordered(one, fns)):
            if i % 50 == 0:
                print(i, len(fns), round(time.time() - t0), flush=True)
    print("done", len(fns), round(time.time() - t0), flush=True)
