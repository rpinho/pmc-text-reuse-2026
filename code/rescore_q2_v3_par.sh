#!/bin/zsh
# A7 rescore, 3 chunks at a time (xargs -P 3; ~5-6 GB peak each).
cd "$(dirname $0)/.."
seq 0 19 | xargs -P 3 -I{} zsh -c '[ -f private/q2c{}_v3_outcomes.csv ] || QDIR=data/q2c{} PFX=private/q2c{} MINV1=100 nice -n 15 .venv/bin/python code/rescore_v3.py > data/v3_c{}.log 2>&1 || echo "v3 rescore {} FAILED"'
echo "v3 rescore all done"
