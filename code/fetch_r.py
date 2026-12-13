"""Download the reference corpus R (FREEZE section 1): latest-version .txt for every PMCID in the
2026-12-11 inventory, into zstd shards of 5,000 docs. Resumable: finished shards are skipped.
Record format inside a shard (after zstd decompress): b"<PMCID.v>\t<nbytes>\n" + utf-8 text bytes.
Usage: fetch_r.py NPROC NTHREAD"""
import os, sys, time
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool
import requests, zstandard

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "r")
SHARD = 5000
NTHREAD = int(sys.argv[2]) if len(sys.argv) > 2 else 32


def ids():
    lat = [l.strip() for l in open(os.path.join(ROOT, "data", "inventory", "latest.txt")) if l.strip()]
    lat.sort(key=lambda k: int(k.split(".")[0][3:]))
    return lat


_S = None


def sess():
    global _S
    if _S is None:
        _S = requests.Session()
        _S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=NTHREAD * 2, max_retries=3))
    return _S


def get(k):
    for i in range(5):
        try:
            r = sess().get(f"https://pmc-oa-opendata.s3.amazonaws.com/{k}/{k}.txt", timeout=60)
            if r.status_code == 200:
                return k, r.content
            if r.status_code in (403, 404):
                return k, None
        except Exception:
            pass
        time.sleep(2 ** i)
    return k, b"__ERR__"


def do_shard(args):
    i, keys = args
    fn = os.path.join(OUT, f"shard_{i:05d}.zst")
    if os.path.exists(fn):
        return i, 0, 0
    with ThreadPoolExecutor(NTHREAD) as ex:
        res = list(ex.map(get, keys))
    cctx = zstandard.ZstdCompressor(level=3)
    tmp = fn + ".tmp"
    miss = err = 0
    with open(tmp, "wb") as fh, cctx.stream_writer(fh) as w:
        for k, b in res:
            if b is None:
                miss += 1
                continue
            if b == b"__ERR__":
                err += 1
                continue
            w.write(f"{k}\t{len(b)}\n".encode())
            w.write(b)
    if err:
        os.remove(tmp)  # scratch tmp file created by this script; retried on next run
        return i, miss, err
    os.rename(tmp, fn)
    return i, miss, err


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    allk = ids()
    jobs = [(i, allk[s:s + SHARD]) for i, s in enumerate(range(0, len(allk), SHARD))]
    print(len(allk), "ids", len(jobs), "shards", flush=True)
    t0 = time.time()
    done = 0
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 12) as p:
        for i, miss, err in p.imap_unordered(do_shard, jobs):
            done += 1
            if done % 20 == 0 or err:
                print(f"{time.strftime('%H:%M:%S')} shard {i} done={done}/{len(jobs)} miss={miss} err={err} "
                      f"{(time.time()-t0)/done:.1f}s/shard", flush=True)
    open(os.path.join(OUT, "DONE"), "w").write(time.ctime())
