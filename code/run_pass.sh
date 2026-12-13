#!/bin/zsh
# Full verbatim pass, memory-bounded (~9-10 GB total), low priority on the shared Mini.
cd "$(dirname $0)/.."
P="nice -n 15 .venv/bin/python"
{ eval $P code/index_r.py df data/q 6 && eval $P code/index_r.py hits data/q 6 && \
  eval $P code/align.py cand data/q && eval $P code/align.py align data/q 6 ; } > data/pass.log 2>&1 \
  && touch data/pass.done || touch data/pass.failed
