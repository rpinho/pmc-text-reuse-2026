#!/bin/zsh
# A7 / P150v3 rescore for every Q2 chunk.
cd "$(dirname $0)/.."
for c in $(seq 0 19); do
  [ -f private/q2c${c}_v3_outcomes.csv ] && continue
  QDIR=data/q2c$c PFX=private/q2c$c MINV1=100 nice -n 15 .venv/bin/python code/rescore_v3.py || { echo "v3 rescore $c FAILED"; exit 1; }
done
echo "v3 rescore all done"
