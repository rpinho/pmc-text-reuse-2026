"""Tokenising and 8-shingle fingerprints (FREEZE sections 2-3, hash per amendment A0 in NOTES.md).
Text -> NFKC lowercase -> utf-8 bytes; a token is a maximal run of a-z bytes of length >= 2.
token id = FNV-1a 64 of the token bytes; shingle hash = splitmix64(sum_j id[i+j] * B^(7-j) mod 2^64);
a shingle is sampled iff hash & 7 == 0."""
import unicodedata
import numpy as np
from numba import njit

K = 8
B = np.uint64(0x9E3779B97F4A7C15)


def norm_bytes(text):
    return np.frombuffer(unicodedata.normalize("NFKC", text).lower().encode("utf-8", "ignore"), dtype=np.uint8)


@njit(cache=True)
def tokens(b):
    n = b.shape[0]
    ids = np.empty(n // 2 + 1, np.uint64)
    st = np.empty(n // 2 + 1, np.int64)
    m = 0
    i = 0
    while i < n:
        c = b[i]
        if c >= 97 and c <= 122:
            j = i
            h = np.uint64(0xcbf29ce484222325)
            while j < n and b[j] >= 97 and b[j] <= 122:
                h = (h ^ np.uint64(b[j])) * np.uint64(0x100000001b3)
                j += 1
            if j - i >= 2:
                ids[m] = h
                st[m] = i
                m += 1
            i = j
        else:
            i += 1
    return ids[:m], st[:m]


@njit(cache=True)
def _mix(z):
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return z ^ (z >> np.uint64(31))


@njit(cache=True)
def shingles(ids):
    """hash of every 8-shingle; position i covers tokens i..i+7."""
    n = ids.shape[0] - 8 + 1
    if n <= 0:
        return np.empty(0, np.uint64)
    out = np.empty(n, np.uint64)
    for i in range(n):
        h = np.uint64(0)
        for j in range(8):
            h = h * np.uint64(0x9E3779B97F4A7C15) + ids[i + j]
        out[i] = _mix(h)
    return out


def doc_hashes(text):
    ids, st = tokens(norm_bytes(text))
    return ids, st, shingles(ids)


def sampled(sh):
    return sh[(sh & np.uint64(7)) == 0]
