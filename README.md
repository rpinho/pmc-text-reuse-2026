# Verbatim text overlap without a detected shared author or citation in ~1M PubMed Central records (2016–2026): an exploratory screen, by field

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25139739.svg)](https://doi.org/10.5281/zenodo.25139739)

We drew 1,000,000 records from the PMC Article Datasets with publication years 2016–2026. Of the 998,260 with
usable text, an amended screen flagged 0.136%. A flag means at least 150 normalized token positions outside sections
labelled methods overlap with an earlier-dated record, where the screen detected neither a common author nor a citation link.

Weighting by a partially blinded AI model's judgments of the top pair gives **0.117%** (95% CI 0.108–0.126%,
conditional on the flags and model labels), about 1 in 860. That is the share of records whose top pair would get a positive AI judgment, not a calibrated prevalence of
plagiarism. How often uncredited copying actually happens, and the net direction of error, are unknown.

## What we found

- **Search scope:** usable records were searched against the successfully indexed part of the 9.43M records listed
  in the collection's inventory (open-access subset, author manuscripts and others). Fetch errors were skipped and
  there is no completeness manifest.
- **Raw screen rate:** 0.136% (1,358 records; 0.129–0.143%). The rate counts tokens of two or more letters.
  Boilerplate-like text, quotations, back matter, other versions of the same work and conference-abstract records
  are removed where the screen detects them.
- **AI judgments:** for 20 random flagged records per field, a partially blinded AI model read the aligned passages of the
  highest-scoring pair and called 84.5% plagiarism-like (185 of 219 decided).
- **Fields:** fields differ (pre-registered test, p = 2 × 10⁻²⁴). Oncology, clinical medicine, molecular biology
  and cardiovascular run at about 2× the six other classified fields: 0.16% vs 0.08% weighted, 0.20% vs 0.09%
  raw.
  - This grouping was chosen after seeing the results.
  - Each field's AI-positive share rests on 20 records.
- **Time:** the rate and both pre-registered recency checks are lower in recent years.

  | Series | 2016 | 2026 |
  |---|---:|---:|
  | Raw screen rate | 0.192% | 0.072% |
  | (b) source ≤ 2015 | 0.179% | 0.003% |
  | (c) source ≥ 2 years older | 0.133% | 0.027% |

  None of them separates a real change from how much earlier literature each year can draw on, so we don't claim
  a decline.

## Limits that matter

- **Status of the rule:** the primary rule (P150v3) is a post hoc amendment, made after an AI study referee found
  two implementation errors in the earlier rule (a "near-unique text" requirement built as a veto, and nested
  paragraphs counted twice).
  - It was committed before the first committed phase-2 output under it (the local history can't show when outputs
    were first generated), after a disclosed trial on the development sample.
  - It cut flags from 1,973 to 1,358.
  - The earlier results stay in `results/q2_*` as an exploratory screen.
- **Planted-copy control (failed):** with retrieval included and only the implant's own words counted, the screen
  recovered 98% of verbatim copies but 68.7% of copies with 10% of words changed, below the pre-set 80% bar. Under
  the frozen protocol the verbatim arm is reported as failed. Most implants were shorter than 150 tokens, so the
  control doesn't test the 150-word threshold itself.
- **Errors push both ways:**
  - **downward:** sources outside the collection; edited copies; paraphrase and methods text, which are not
    counted; and an earlier score gate on which pairs were rescored. Of usable, DOI-mapped records retracted for
    text or article plagiarism, the screen flags 10.4% (a hit anywhere; the reason mapping was not checked).
  - **upward:** AI false positives; shared authors the name matcher misses; citations it doesn't parse; and common
    templates.
- **No human reference standard:** every pair judgment is a model's.

## What this is and isn't

- **Peer review:** it is not peer-reviewed. A clean-room AI referee audited the study over three rounds
  (`referee/`).
- **No individual findings:**
  - no flagged records, pairs or authors are published;
  - `data/` lists the two random samples (PMCID, version key, year, field), with no outcomes, so others can
    reproduce the draw;
  - being in a sample means nothing about a record.
- **No country or institution rates:**
  - Country tables are withheld: the affiliation fallback misreads US state abbreviations (for example "VA" as the
    Holy See), and we haven't validated it.
  - Institution rates are not released: too few records carry ROR IDs, and our name-matching extension failed its
    validation gate.

## Files

- `REPORT.md` is the full write-up; `PRIOR_ART.md` covers existing work (written before the data; its "what this
  adds" section lists plans).
- Pre-registration: `FREEZE.txt` (phase 1) and `FREEZE_P2.txt` (phase-2 amendment, before phase-2 data).
- `NOTES.md` holds the dated amendments A0–A7 and run notes. In this copy, one paper identifier and an internal role
  name were removed.
- `GIT_HISTORY_WORKING_REPO.txt` is the working repository's commit log with times. It is local and unsigned, so it
  shows order, not proof.
- `code/` and `run_all.sh` give the pipeline and an outline of the steps (not a tested clean-start workflow).
- Results:
  - `results/q2v3_*`: the primary results;
  - `results/q2_*`: the earlier P150v2-as-run screen;
  - `results/table_*`: phase-1 pilot under the original P150;
  - `results/c1_*`, `results/c2_*`: controls (`c1_planted_v3b.json` is the current C1).
- `referee/` holds the study referee's reports and our responses.
- `data/SHA256SUMS` lists the hashes of the released sample files.

## Credits

- **Idea:** TMT (@TMTLongShort), on a podcast: scan every paper for plagiarism and look for systemic patterns by
  discipline. The corpus-scan approach was inspired by Blacklight (@BlacklightSci).
- **Method:** common-author / cited / neither split from Citron & Ginsparg (PNAS 2015).
- **Data:** NCBI PMC Article Datasets (AWS Open Data); Retraction Watch database (Crossref, CC0); ROR (CC0).
- **How it was made:** AI agents (Claude) did the analysis and the pair judgments; a separate AI model refereed the
  study. I directed it.

License: CC-BY-4.0 for this repository's original code, text and aggregate tables (see `LICENSE`).
