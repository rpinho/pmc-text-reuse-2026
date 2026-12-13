# Verbatim text overlap without a detected shared author or citation in ~1M PubMed Central records, 2016–2026: an exploratory screen, by field

Status: an exploratory screen with a locally pre-registered protocol and dated amendments. The primary rule
reported here (P150v3) is a post hoc amendment, described in §6. A clean-room AI referee audited the study over
three rounds (`referee/`). It is not peer-reviewed. Every per-pair judgment came from an AI model; there is no
human reference standard. No individual findings (flagged papers, pairs or authors) are published.

## 1. Headline

We drew 1,000,000 records from the PMC Article Datasets with publication years 2016–2026. Of the 998,260 that had
usable text, the amended screen flagged **0.136%** (1,358; Wilson 95% CI 0.129–0.143%). A flag means at least 150
normalized token positions outside sections labelled methods overlap with an earlier-dated record, where the screen detected neither
a common author nor a citation link between the two.

For a random sample of 20 flagged records per field, a partially blinded AI model judged the highest-scoring pair from aligned
passages. It called **84.5%** plagiarism-like (185 of 219 decided). Weighting each field's flags by that field's
share gives **0.117%** of records, about 1 in 860. The 95% interval, 0.108–0.126%, is conditional on the flags and model labels. That is the
estimated share of records whose top pair would get a positive AI judgment. It is not a calibrated prevalence of
plagiarism.

**How often uncredited copying actually happens, and which way the net error goes, are unknown.** Errors push both
ways:
- **Downward:**
  - sources outside the collection can't be found;
  - edited copies are recovered less often;
  - paraphrase and methods text are not counted;
  - pairs below an earlier score gate were never rescored (§5).
  Of usable, DOI-mapped records retracted for text or article plagiarism, the screen flags 10.4% (a hit anywhere
  in the record; the reason mapping was not checked).
- **Upward:**
  - AI false positives;
  - shared authors the name matcher misses;
  - citations it fails to parse (we found one judged-positive pair whose query links to the source in its body
    text);
  - common upstream sources and templates.

The planted-copy control failed its pre-set bar for edited copies, so under the frozen protocol the verbatim arm
is reported as failed (§5, C1).

This is the third version of the headline. Fixing two implementation errors found by the study referee cut raw
flags by 31% (1,973 to 1,358) and the weighted estimate by 7.6% (0.126% to 0.117%). The weighted change also
reflects a new referee draw and new prompts (§6).

## 2. By field

Fields differ under the pre-registered test (chi-square across the ten classified fields p < 0.001, and at least
one pair of non-overlapping Wilson CIs). The result is chi-square = 133.8 on 9 df, p = 2 × 10⁻²⁴, with 18 of 45
pairs non-overlapping. The test treats records as independent, though they share journals, sources and templates.

| Field (journal-level MeSH rules) | Records | Flags | Raw | 95% CI | AI-positive (Wilson 95%) | Weighted |
|---|---:|---:|---:|---|---|---:|
| Oncology | 39,944 | 94 | 0.235% | 0.192–0.288 | 18/20 (70–97%) | 0.212% |
| Clinical medicine (other) | 126,712 | 275 | 0.217% | 0.193–0.244 | 16/20 (58–92%) | 0.174% |
| Molecular & cell biology, genetics | 63,693 | 99 | 0.155% | 0.128–0.189 | 16/20 (58–92%) | 0.124% |
| Cardiovascular & metabolic | 29,910 | 43 | 0.144% | 0.107–0.194 | 18/20 (70–97%) | 0.129% |
| Unclassified (no journal rule) | 411,683 | 539 | 0.131% | 0.120–0.142 | 18/20 (70–97%) | 0.118% |
| Microbiology, infection & immunology | 48,985 | 56 | 0.114% | 0.088–0.148 | 18/20 (70–97%) | 0.103% |
| Public health & health services | 37,799 | 41 | 0.108% | 0.080–0.147 | 17/20 (64–95%) | 0.092% |
| Neuroscience & psychology | 53,772 | 53 | 0.099% | 0.075–0.129 | 14/20 (48–85%) | 0.069% |
| Ecology, environment, agriculture & food | 45,423 | 43 | 0.095% | 0.070–0.127 | 16/20 (58–92%) | 0.076% |
| Chemistry, materials & engineering | 58,793 | 53 | 0.090% | 0.069–0.118 | 16/19 (62–94%) | 0.076% |
| Multidisciplinary | 81,546 | 62 | 0.076% | 0.059–0.097 | 18/20 (70–97%) | 0.068% |

Descriptive grouping, chosen after seeing the round-1 table: oncology, clinical medicine, molecular biology and
cardiovascular run at **about 2× the six other classified fields**. Raw: 0.196% vs 0.094% (2.1×). Weighted:
0.162% vs 0.079% (2.1×). Against the six fields plus Unclassified the ratio is 1.7× raw and 1.6× weighted.

Caveats:
- Each field's AI-positive share rests on 20 sampled records (19 decided in chemistry).
- Fields are assigned from the journal.
- Journal mix, article types, how well each field's sources are covered by the collection, and the error mix may
  all contribute. We did not compute the planned per-field coverage indicator or journal-clustered intervals.

## 3. Time

| Year | Records | P150v3 | (b) source year ≤ 2015 | (c) source ≥ 2 years older |
|---|---:|---:|---:|---:|
| 2016 | 46,446 | 0.192% | 0.179% | 0.133% |
| 2017 | 50,659 | 0.199% | 0.148% | 0.128% |
| 2018 | 55,802 | 0.168% | 0.097% | 0.100% |
| 2019 | 64,017 | 0.131% | 0.053% | 0.081% |
| 2020 | 88,617 | 0.165% | 0.041% | 0.080% |
| 2021 | 106,232 | 0.147% | 0.030% | 0.068% |
| 2022 | 118,611 | 0.148% | 0.017% | 0.074% |
| 2023 | 107,964 | 0.141% | 0.014% | 0.069% |
| 2024 | 112,482 | 0.127% | 0.011% | 0.071% |
| 2025 | 130,597 | 0.102% | 0.005% | 0.057% |
| 2026 | 116,833 | 0.072% | 0.003% | 0.027% |

All three series are lower in recent years. We do not claim that copying has declined, for these reasons:
- Check (b)'s fixed source window, ending in 2015 inclusive, is a shrinking share of what later records can draw
  on.
- Check (c) leaves source supply changing over time.
- Recent records have had less time to be corrected.
- 2026 deposits are partial.
- 24 flagged records have a JATS year that differs from the year in the sample table.

## 4. Country and institution

**Country tables are withheld in this version.** The pre-registered country assignment uses the JATS country
element, else the embedded ROR record, else the last comma-separated part of the affiliation text. Usually that is
the first author's first affiliation, but the code can fall back to the first available one. The study referee
showed that the last fallback misreads US state abbreviations: an address ending "VA 22903" maps to the Holy See,
"NC 27710" to New Caledonia and "MD 20892" to Moldova. Other two-letter collisions
are likely. We have not validated the fallback, so we don't publish per-country rates.
- What we can say: 120 codes reach 100 records, covering 760,811 records. 234,976 records (23.5%) have an
  unresolved country (`results/q2v3_country_summary.json`).
- The phase-1 and earlier country tables use the same fallback and are withheld too.

Institutions are not released:
- The pre-registered route was ROR IDs embedded in affiliations, which 77,710 records (7.8%) carry.
- The name-matching extension failed its validation gate: precision 2,771/3,258 = 0.851 against a 0.90 bar, among
  3,699 phase-1 records with embedded IDs (`results/ror_validation.json`).
- With embedded IDs only, 314 institutions reach 50 records, but 289 have no flags and none has more than two.

## 5. Methods (definitions in `FREEZE.txt`, `FREEZE_P2.txt`, `NOTES.md`)

**Population and samples**
- The reference collection R is the 9,429,643 PMCIDs listed in the 2026-12-11 PMC Article Datasets inventory
  (open-access subset, author manuscripts and other collections; not all of PubMed Central), latest version, plain
  text.
- Fetching retried transient errors up to five times and skipped objects that returned 403 or 404. A shard could
  still be marked done after errors. There is no completeness manifest, so we can't certify that every listed
  record was searched.
- Phase-1 query set: 50,000 records stratified 5,000 per field, drawn for an unrelated pilot before this work.
- Phase-2 query set: 1,000,000 PMCIDs drawn uniformly (seed 1212) from inventory records with PMC-ids years
  2016–2026, excluding phase 1. 998,260 had usable XML text.
- Two sensitivities:
  - 89 phase-1 control records recur as phase-2 queries; excluding them gives 0.1356%.
  - One query lacked pair metadata (NOMETA) and is not among the flags; counting it would give 1,359.

**Query text**
- Abstract and body paragraphs from the JATS XML, with a paragraph dropped if its normalized text is contained in
  an earlier one (A7(i)). This also drops unrelated repeated substrings.
- Removed before counting:
  - back matter, tables, figures, captions, display quotes and formulas;
  - inline quotations of three or more words;
  - sections with acknowledgement, funding, conflict, contribution, data-availability, ethics, abbreviation or
    supplementary titles;
  - short paragraphs opening with funding, conflict, affiliation or consortium wording (A6(iii)).
- Methods paragraphs, identified by section type or title, are not counted. Protocol text under other titles can
  survive.

**Matching**
- Tokens are runs of two or more letters after NFKC lowercasing.
- **Candidate pairs:** at least four shared sampled 8-token fingerprints (1-in-8 sampling) that occur in at most
  50 R documents. Pairs with no metadata path were not fetched (A2).
- **Alignment:** exact alignment on all 8-token shingles; matched tokens merge into runs across gaps of up to 10.
- **A7(ii) mixed support:**
  - a matched token is dropped only if every sampled fingerprint covering it occurs in more than 5 R documents;
  - a run counts if it keeps at least 12 tokens and contains at least one sampled fingerprint in at most 5 R
    documents.
  - Gaps, vetoed and leaked positions can bridge a run. A run's anchor can lie in methods or masked text, and
    methods tokens count toward the 12-token minimum.
- **Count:** the union of counted runs outside methods. It can join separated fragments matched anywhere in R.
- **Score gate (disclosed in round 2):** P150v3 was computed only for pairs whose earlier score (P150 coverage, v1)
  was at least 100. A pair below that gate could reach 150 under A7, and there is no guarantee against it:
  - among the 1,550 qualifying pairs, 28 scored above their v1 values;
  - two records depended on increases from below 150 (137 to 152, 145 to 150);
  - on the phase-1 sample with no gate, no flag came from a pair below 150.
  So P150v3 is defined conditional on candidate retrieval, A2 reachability and the v1 gate.

**Pairs**
- Common author (AU): the same normalized surname and first initial, or the same ORCID.
- Cited (CI): either reference list contains the other's DOI, PMID or PMCID among parsed link types.
- Neither (UN).
- Only UN pairs dated earlier at month resolution count. Year-only dates are set to December. 220 flagged records
  (16%) are flagged only through same-year pairs; excluding them gives 0.114%.
- Not counted:
  - same-work pairs (same identifier or title, notices, related-article links);
  - sources with no listed authors;
  - meeting, abstract or supplement items (A6(i)).
- These are operational rules: name collisions hide reuse, and missed name variants or unparsed references create
  false UN pairs. In the referee's checks, one judged-positive query linked to its source four times in body text,
  and another listed the source DOI in back matter outside the parsed link types.

**Pair referee (A7(vi))**
- Sample: one pair per sampled record, the one with the most counted words (ties go to the lexicographically
  largest source key). Seed 1213, 20 per field.
- Shown to a clean-room Claude Opus model:
  - counted runs, longest first, until the shown query text reaches about 1,600 tokens: each run's query text next
    to an R window built from the first R occurrence of each matched shingle (or, when those occurrences are
    dispersed, a window around their median), with up to 30 tokens of context (the frozen protocol said 200
    words);
  - normalized author names and initials (up to 40), dates, the detector's citation flag, and the section label
    where each block starts.
- Normalization drops punctuation, numbers and citation cues. Blinding is partial: the model does not see field,
  journal, country or institution, but the text can reveal them.
- Within a paragraph the display keeps the original characters; across paragraphs it collapses to tokens. Runs are
  shown longest first, markers can span gaps and vetoed text, and the prompt's "word-for-word" description is too
  strong.
- The referee found displays imperfect:
  - 8 of 1,199 displayed blocks (5 pairs) share no 8-token sequence between the marked regions;
  - in 23 pairs (18 judged positive), the displayed blocks support fewer than 150 tokens, though matches can lie
    outside the display;
  - in 58 pairs (50 judged positive), the displayed support is below the recorded score.
- Verdicts on 220 pairs:
  - plagiarism-like 185;
  - boilerplate or standard 11;
  - quotation or attributed 11;
  - other legitimate 6;
  - self or group reuse missed by the author matcher 6;
  - unsure 1.
- The study referee, also a model and reading 27 cases with the verdicts visible, kept 11 of 15 random positives as
  substantive leads.
- **Estimate:** each field weighted by its own flag count. The interval uses the stratified variance with flag
  counts held fixed; record sampling, model error and clustering are not included. Counting the unsure pair as
  negative changes the estimate from 0.1167% to 0.1165%. Top-pair precision is not the probability that a flagged
  record has any qualifying pair (139 flagged records have more than one eligible pair).

**Controls**
- **C1, planted copies (FREEZE §8: 150 verbatim and 150 with 10% of words replaced).**
  - Implants were 150 whitespace words: a median of 139 tokens in the verbatim arm and 138 in the edited arm. Only 22 of 300 are 150
    tokens or more.
  - Under A7, a copy counts as recovered only if the frozen candidate step retrieved the host-to-donor pair and the
    A7 counted mask covers at least half the implant's own tokens (the A3 bar)
    (`code/eval_c1_v3b.py`, `results/c1_planted_v3b.json`).
  - **Verbatim: 147 of 150 recovered (98%; bar 95%). Edited: 103 of 150 (68.7%; bar 80%). FAILED.**
  - Retrieval alone recovered 147 verbatim and 121 edited copies. Only 7 verbatim and 0 edited hosts reach 150
    counted tokens against their donor, so C1 does not test the 150-word threshold.
  - The located implant was the first exact occurrence of its token sequence after deduplication; we did not check
    that each occurrence is unique. Synthetic hosts have no metadata or methods labels, so C1 bypasses A2, the v1
    gate, XML exclusions and pair classification. It tests candidate retrieval plus A7 coverage, not end-to-end
    sensitivity.
  - An earlier known-donor version (`results/c1_planted_v3.json`, 149 and 116) skipped retrieval and counted
    matches anywhere in the host; it is superseded.
  - No C1 was computed under P150v2-as-run.
  - Under the frozen protocol a C1 failure means the verbatim arm is reported as failed, and it is.
- **C2, Retraction Watch.** A hit anywhere in the record counts. Of 596 DOI-mapped, usable records retracted for text or article plagiarism (any listed
  reason), the screen flags 62 under P150v3 (10.4%), 68 under P150v2-as-run and 73 under P150.
  - 113 (19.0%) are flagged by P150 or CI150, the frozen measure.
  - Of 492 retracted for duplication, 111 are flagged by AU150 or DUP.
  - Not checked: whether a flag hits the retracted passage. In `controls.py`, missing DOIs can match each other and
    a duplication row can overwrite a plagiarism label for the same paper, with unknown effect. The 68 and 62
    counts have no reason-level results file; only 73, 113 and 111 are in `results/c2_retraction_watch.json`.

## 6. How the primary rule changed

| Rule | Status | Phase-1 flags (n = 49,954) | Phase-2 flags (n = 998,260) | AI-positive top pairs |
|---|---|---:|---:|---|
| P150 | frozen 2026-12-11, before data | 129 (0.258%) | 3,142 (0.315%) | phase 1: 61/123 (49.6%) |
| P150v2-as-run (A6) | after the phase-1 referee | 85 (0.170%) | 1,973 (0.198%) | phase 2: 150/219 (68.5%), excerpt prompts |
| **P150v3 (A7)** | post hoc, after the phase-2 v2 results and study-referee round 1 | 60 (0.120%) | **1,358 (0.136%)** | phase 2: **185/219 (84.5%)**, aligned prompts |

- **A6.** Phase-1 precision fell below the 0.60 gate. A6 excluded authorless sources and meeting items, aimed to
  keep only near-unique text (the implementation was a veto, see A7) and dropped leaked front-matter paragraphs. It
  was declared before it was computed, but designed from the phase-1 referee's reasons.
- **A7.** The study referee found two errors:
  - A6's near-unique rule had been built as a veto, so a passage with no near-unique support still counted;
  - nested paragraphs were extracted twice.
  A7 counts nested text once and requires near-unique support in each run.
- **Post hoc status.** A7 is a new rule chosen with the earlier phase-2 results and the round-1 critique in view.
  It was committed (18:43) before the first committed phase-2 P150v3 output (the local history can't show when
  outputs were first generated), after a disclosed trial on the phase-1 development
  sample. The testing criterion (≥ 150 words) was pre-specified; this endpoint was not.
- **The literal reading of A6,** counting only tokens directly under a sampled near-unique fingerprint, was tried on
  phase 1 (10 flags) and not adopted. For an isolated 150-token verbatim copy with independent 1-in-8 sampling, it
  covers about 95 tokens in expectation, and covering all 150 has probability about 10⁻⁸. A 150-word copy would
  almost never reach 150 under it. It is not strictly impossible, and it is unrelated to C1's half-implant bar.
- **Rise in AI-positive share (68.5% → 84.5%).** It is consistent with A7 removing weak matches, with the new
  prompts, which show aligned passages; the old ones showed v1 spans and one source window. The referee
  found mixed evidence:
  - of the old reviewed pairs, 113 of 150 positives and 35 of 69 negatives survive A7;
  - among 42 identical pairs judged twice, 31 positives stayed positive and 5 of 7 "standard" verdicts became
    positive.
  We can't separate these effects, or the new draw.
- **Exploratory as-run results.** The P150v2-as-run results stay in `results/q2_*.csv`, labelled exploratory. On
  phase 1, P150v3 still ranks the four biomedical fields near the top, but its field test (p = 0.008) does not meet
  the bar at n = 50,000.

## 7. Protocol reconciliation

- **Done as designed (some under amended definitions, as listed next):**
  - the field test;
  - the recency checks (b) and (c);
  - Wilson CIs;
  - the precision gate (it fired);
  - the ROR gate (it failed, so name matching was not used);
  - controls C1 (failed; reported via the A3 definition and a round-2 replacement evaluation) and C2 (A3 broadened
    the duplication reasons).
- **Changed by dated amendment:**
  - A0, the hash function;
  - A1, removal of common text;
  - A2, metadata fetched only for reachable pairs;
  - A3, control definitions;
  - A4, country fallback;
  - A5, paraphrase design;
  - A6 and A7, the primary rule.
  - P150 itself already used A0–A3.
- **Other deviations:**
  - The precision weights use phase-2 judgments, where P2.3 named phase-1 weights for the other branch of the
    gate. A comparison with phase-1 weights is not given.
  - The C3 evidence display changed: aligned windows with 30 tokens of context, against 200 words in the frozen
    protocol.
  - The pair-referee sample was redrawn with seed 1213.
- **Not done:**
  - the per-field reference-coverage indicator;
  - the phase-2 year-adjusted model;
  - field-by-country and department tables for phase 2;
  - phase-1 precision tables in `results/`;
  - several secondary outcomes beyond those reported;
  - figures;
  - the paraphrase arm and C5, deferred to a later version under the same concept DOI.
- **Withheld:** institution and country tables, and all per-record outputs.
- **Exception to FREEZE §6:** the released sample lists identify papers. They carry no outcomes.
- **Engineering:**
  - Phase 2 ran in 20 chunks of 50,000 records, with each process held under a guard of about 12 GB.
  - Fingerprint frequencies are counted over all available R shards for every chunk.
  - Engineering changes were checked for identical output on test sets; NOTES records those checks, and their logs
    are not released.

## 8. Prior work

See `PRIOR_ART.md`. Closest:
- Citron & Ginsparg 2015 (arXiv to 2012, the AU/CI/UN split);
- Sun et al. 2010 (72,011 PMC papers);
- Déjà vu (MEDLINE abstracts);
- Webis-STEREO-21 (4.27M CORE papers to 2018);
- Gipp et al. 2013 (detection evaluation in PMC);
- the 2021 Scientometrics systematic review of software-assisted plagiarism prevalence studies
  (doi:10.1007/s11192-021-04140-5).
We did not find a published per-record rate of this kind by field for 2016–2026 PMC records with an AI-judged
precision sample. Our search was limited, so that is not proof none exists.

## 9. Reproduction

`run_all.sh` is an outline of the steps, not a tested clean-start workflow. It does not create the private
directories or propagate every failure, and it omits the upstream builders for the journal map and the model
wrapper. Inputs:
- the PMC Article Datasets inventory and texts (AWS Open Data; the corpus alone is about 135 GB, plus caches and
  indexes; we did not measure the total);
- NCBI's PMC-ids.csv;
- a journal-to-MeSH map built from NLM's serials file;
- the Retraction Watch CSV (Crossref);
- ROR v2.16;
- an account for a Claude model for the pair referee.
Per-record outputs are not released.

## 10. Credits

- **Idea:** TMT (@TMTLongShort), on a podcast: scan every paper for plagiarism and look for systemic patterns by
  discipline. The corpus-scan approach was inspired by Blacklight (@BlacklightSci).
- **Method:** the AU/CI/UN split from Citron & Ginsparg (PNAS 2015).
- **Data:** NCBI PMC Article Datasets; Retraction Watch database (Crossref); ROR.
- **How it was made:** AI agents (Claude) did the analysis and the pair judgments, and a separate AI model refereed
  the study. I directed it.
