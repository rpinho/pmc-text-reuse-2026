#!/bin/zsh
# Phase 2 (FREEZE_P2): 20 chunks of 50k, memory-bounded, nice 15, cached R fingerprints (RFP=1).
cd "$(dirname $0)/.."
export RFP=1
P="nice -n 15 .venv/bin/python"
for c in $(seq 0 19); do
  D=data/q2c$c
  [ -f $D/chunk.done ] && continue
  echo "$(date +%H:%M:%S) chunk $c start"
  eval $P code/merge_q2.py $c && eval $P code/index_r.py build $D && \
  eval $P code/index_r.py df $D 6 && eval $P code/index_r.py hits $D 6 && \
  eval $P code/align.py cand $D && eval $P code/align.py align $D 6 && \
  eval $P code/classify.py $D private/q2c$c && \
  touch $D/chunk.done || { echo "chunk $c FAILED"; touch data/q2.failed; exit 1; }
  echo "$(date +%H:%M:%S) chunk $c done"
done
touch data/q2.done
