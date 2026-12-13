#!/bin/zsh
# Reproduction OUTLINE, not a tested clean-start workflow. Missing inputs you must supply: data/inventory/latest.txt
# (PMCID.version list from the PMC Article Datasets inventory manifest), PF_DIR with PMC-ids.csv.gz and data/journals.pkl
# (journal -> MeSH, built from NLM's serials file), and a clean-room wrapper for the referee calls. Needs the ~135 GB corpus plus caches and indexes (total not measured) and many CPU-hours. Steps run from the repo root
# with a Python 3.12 venv at .venv (requirements.txt). Inputs are public; PF_DIR must hold NCBI's PMC-ids.csv.gz
# and the journal-field map used by code/fields.py; sources/ror/ holds the ROR v2.16 JSON (Zenodo,
# doi:10.5281/zenodo.24378467); sources/retraction_watch.csv is Crossref's Retraction Watch export.
set -e
cd "$(dirname $0)"
P=".venv/bin/python"
# 1. Reference corpus R: every PMCID in the PMC Article Datasets inventory (2026-12-11), plain text.
$P code/fetch_r.py 12 32
# 2. Phase 1: prepare the 50k query set and controls (C1 planted, C2 Retraction Watch), then match.
$P code/prep_q.py data/q_sample.csv data/q
$P code/controls.py
$P code/index_r.py build data/q
zsh code/run_pass.sh
$P code/classify.py data/q private/pilot
$P code/eval_c1.py; $P code/eval_c2.py
$P code/aggregate.py private/pilot_outcomes.csv
$P code/referee_pairs.py private/pilot_pairs.pkl private/pilot_outcomes.csv 4   # clean-room Claude referee
$P code/rescore_v2.py                                                            # amendment A6, phase-1 rescore
# 3. Phase 2: 1M query set (data/q2_sample.csv.gz, seed 1212), fetched in 20 chunks.
$P code/sample_q2.py; $P code/prep_q2.py
$P code/rcache.py 6                       # cached sampled fingerprints of R (identical results, faster)
zsh code/run_q2.sh                        # per chunk: index, df, hits, candidates, alignment, classification
zsh code/rescore_q2.sh                    # P150v2 per chunk
$P code/agg_q2.py; $P code/country_q2.py
$P code/ror_match.py                      # P2.2 validation (failed its gate; not used)
$P code/referee_q2.py 4; $P code/prec_q2.py      # P150v2-as-run (exploratory)
# 4. Amendment A7 (primary, P150v3)
QDIR=data/q PFX=private/pilot MINV1=0 $P code/rescore_v3.py
$P code/eval_c1_v3.py; $P code/eval_c1_v3b.py   # v3b (retrieval-inclusive, implant-specific) is the reported C1
zsh code/rescore_q2_v3_par.sh
$P code/agg_q2_v3.py; $P code/country_q2_v3.py
$P code/referee_q2_v3.py 4; $P code/prec_q2_v3.py
