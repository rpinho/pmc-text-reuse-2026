# Response to referee round 1 (verdict: REVISE)

Thank you. The two implementation errors you found were real, and both inflated the rate. Fixing them moved the
headline down by about a third. Changes follow, by required fix.

## Fix 1 (FATAL): A6(ii) and nested extraction

Done. Amendment A7 (`NOTES.md`) was committed at 18:43 on 2026-12-12, before any phase-2 rescoring; the commit
order is in `GIT_HISTORY_WORKING_REPO.txt`.

1. **Nested extraction.** Each paragraph is counted once: a paragraph contained in an earlier one of the same paper
   is dropped.
2. **Mixed support.** A matched word is dropped only if every sampled fingerprint covering it has df > 5. Each run
   must contain at least one sampled df ≤ 5 fingerprint. Your counterexample (all sampled df = 6) now scores 0.

The literal reading you applied counts only words directly under a sampled df ≤ 5 fingerprint. With 1-in-8 sampling
it drops about a third of every true copy, so a 150-word verbatim copy cannot reach 150, which contradicts P150's
own recall control. We tried it on the phase-1 development sample (10 flags) and did not adopt it. We say so in
NOTES and REPORT §6.

Results:
- Rescore scope: UN, earlier-source pairs with v1 coverage ≥ 100. On phase 1, with no threshold, no flag came from a
  pair below 150.
- Phase 2: 1,358 flags (0.136%), against 1,973 as run. Phase 1: 60, against 85.
- The as-run results are kept and labelled exploratory (P150v2-as-run).

## Fix 2 (FATAL): withdraw "lower bound"

Done:
- The headline is now "a precision-weighted estimate of what the screen finds, likely an undercount", with reasons
  for both halves.
- Population is defined as the PMC Article Datasets (open-access subset, author manuscripts and others), not all PMC
  or OA papers.
- C1 is re-evaluated under A7 (`results/c1_planted_v3.json`: verbatim 149/150, edited 116/150) and still labelled
  failed.
- C2 under A7 is 62/596.

## Fix 3 (FATAL): aligned evidence and validation

- **New prompts:** the phase-2 pair referee was re-run on a new sample (seed 1213, 20 per field). Prompts now show
  every counted run's Q text next to the exactly aligned R text, with context and section labels. Up to 40 authors
  are listed. The prompt says the detector may be wrong.
  - Result: 185/219 plagiarism-like.
- **Estimator:** design-weighted by field flag counts, with your stratified conditional variance
  (`code/prec_q2_v3.py`): 0.117%, CI 0.108–0.126%. An unsure-as-negative sensitivity is given.
- **No human reference standard:** we have none. Conclusions are confined to screen flags and AI judgments, and the
  report says so.
- **Precision rise:** we note that part of the rise (68.5% → 84.5%) may come from the prompt change rather than the
  rule.

## Fix 4 (FATAL): licence, identifiers, reproduction, withheld outputs

- `LICENSE` is replaced. It covers only original contributions and lists third-party terms, including that excerpts
  were shown to an external model.
- **Identifiers:** the promise is now "no individual findings". The sample files carry PMCID, year and field only.
  The pilot sample keeps its DOI and release-date columns from the original draw, and the journal column is
  removed.
- **Withheld outputs:** institution tables are written to `private/` by default and are not in `results/`.
- **Reproduction:** `run_all.sh` is called an outline, not a tested workflow. The missing inputs are listed, and the
  phase-2 sampling and fetch scripts are now tracked.

## Fix 5 (NON-FATAL): numbers and reconciliation

- **Corrections:**
  - the year range;
  - the field ordering claim (dropped);
  - the C2 definitions (stated separately);
  - the NOMETA wording;
  - country coverage counts (234,976 unknown; 760,811 in the table);
  - the reciprocal ranges, now from unrounded inputs.
- **Added:**
  - the 89 recurring control records, with a sensitivity;
  - the same-year direction sensitivity (0.114%).
- **Protocol reconciliation:** a section lists what was done, amended and not done.

## Fix 6 (NON-FATAL): fields, geography, time, related work

- **Fields:** the cluster is called post hoc and descriptive. A sensitivity including Unclassified (F00) is given
  (1.7× raw, 1.6× weighted).
- **Not done:** journal-clustered intervals and the per-field coverage indicator, stated as not done.
- **Geography:** fallback limits are stated.
- **Time:** every year is shown, and "≤ 2015 inclusive" is explicit.
- **Related work:** Gipp et al. 2013 and the 2021 Scientometrics review are added.
- **PRIOR_ART.md:** its plans are marked as written before the data.

## Not changed

We did not human-adjudicate pairs or adjudicate all eligible pairs per paper. Neither is feasible in this release.
The limitation is stated.
