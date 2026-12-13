#!/bin/zsh
# P150v2 rescore for every Q2 chunk (run after run_q2.sh; the in-loop env passing did not work).
cd "$(dirname $0)/.."
for c in $(seq 0 19); do
  [ -f private/q2c${c}_v2_outcomes.csv ] && continue
  export QDIR=data/q2c$c PFX=private/q2c$c
  nice -n 15 .venv/bin/python code/rescore_v2.py || { echo "rescore $c FAILED"; exit 1; }
done
echo "rescore all done"
