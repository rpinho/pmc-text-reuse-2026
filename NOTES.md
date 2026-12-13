# Notes and dated amendments

- 2026-12-11: data/q_sample.csv sha256 4e62ec9751878148eadac984f58884f64228c557c433bf7d0e6bc1612798911c (copy of paper_forensics_1211/data/sample.csv).
- 2026-12-11: code/fields.py is a copy of paper_forensics_1211/code/sample.py (field rules F01-F10).
- 2026-12-11, amendment A0 (before any data computation): token ids are FNV-1a 64 of the token bytes, not
  blake2b, and the rolling shingle hash is passed through the splitmix64 finalizer before sampling (hash & 7 == 0).
  This is only for speed (numba). It is deterministic and equivalent in role.
- 2026-12-11, amendment A1 (before any data computation): FREEZE 4 says "a run counts if it contains no
  fingerprint with df > 50". Read literally, one common phrase inside a long copied passage would discard the
  whole passage. Replaced with: q tokens covered by a matched sampled shingle whose df > 50 are removed from the
  run before counting. The run counts if >= 12 q tokens remain, and covered_words counts only the remaining
  tokens. Fully common boilerplate runs still drop out, because sampled shingles cover them end to end.
- 2026-12-11, amendment A2 (before any data computation): pair metadata (r's JATS) is fetched only for
  candidate pairs that can reach some outcome, i.e. covered non-methods words >= 50, or methods-inclusive
  covered words >= 150, or frac >= 0.20. Pairs below all of these cannot change any frozen outcome.
- 2026-12-11, amendment A3 (before any data computation): the Retraction Watch Reason labels are spelled
  "Plagiarism of Text", "Plagiarism of/in Article" (plagiarism set) and "Duplication of/in Article",
  "Duplication of Text" (duplication set; papers already in the plagiarism set are excluded from it). Only rows
  with RetractionNature == "Retraction" are used. Mapping is OriginalPaperDOI -> PMCID via PMC-ids.csv.gz.
  C1 definitions:
  - base and donor bodies are the text between the header block (third "====" separator line) and the
    "References" line, requiring >= 1,500 words;
  - the donor passage is 150 whitespace words starting at 40% of the donor body, spliced at the base's midpoint;
  - the 10% edits are 15 words replaced by alphabetic words of length > 3 drawn from the base;
  - "recovered" means the (synthetic q, donor) pair is aligned with covered tokens >= 50% of the planted
    passage's tokens.
  Control queries join the Q index before the R pass. They are never counted in Q rates.
- 2026-12-11, amendment A4 (before any data computation): country order is
  1. the JATS <country> element;
  2. if absent and the first affiliation carries a ROR ID, the ROR record's country;
  3. otherwise the last comma token of the affiliation text.
  Department tables group by the normalised department name (e.g. "surgery") across all Q papers, with n >= 100.
  They are never broken down by institution.
- 2026-12-11, amendment A5 (before any data computation), paraphrase arm:
  - R lead = the first 1,500 characters after the third "====" separator line of the .txt.
  - Null pairs for tau: R docs are assigned a field by the same journal-MeSH rules (PMC-ids journal title ->
    paper_forensics_1211 journals map).
  - C5: inserting a paraphrase into a random R doc would make retrieval fail by construction, because the arm
    retrieves by topic. So the base doc for each planted paraphrase is the donor's nearest lead neighbour in R
    (not the donor itself).
  - C5 reports two recalls: retrieval (donor among the top 10) and paragraph level (the planted paragraph has
    cosine >= tau with its donor paragraph).
  - The paper-level PARA rule (>= 3 paragraphs) cannot be triggered by one planted paragraph, so C5 is
    paragraph-level only.
- 2026-12-11, fabricated-references module: proposed by the coordinator (motivating case: a publicly reported retracted
  meta-analysis whose cited studies do not exist; identifier removed in this release copy). Dropped before any data was
  collected (coordinator decision (b)). Reason: the same check had already been run at scale on the same
  corpus:
  - Topaz et al., Lancet 2026, doi:10.1016/S0140-6736(26)00603-3: PMC OA 2023 to Feb 2026, 2.5M papers and
    97.1M references with DOI or PMID; 2,810 papers with fabricated citations, rising from 1 in 2,828 (2023)
    to 1 in 277 (early 2026);
  - Zhao, Wang, Stuart, De Vaan, Ginsparg, Yin, arXiv:2605.07723: 111M references across arXiv, bioRxiv, SSRN
    and PMC, with field breakdowns.
  A 50k-paper pilot would have produced about 50-150 flags, underpowered by field and not new.
- 2026-12-12: FREEZE_P2.txt (phase-2 amendment) committed before any phase-2 data; sha256 529ba4d995577b61...
- 2026-12-12, phase-1 referee result (C3): pooled precision 61/123 = 0.496 (Wilson 0.41-0.58); 1 UNSURE, 0
  failed calls.
  False positives:
  - BOILERPLATE_OR_STANDARD 26 (assay protocols outside "methods"-titled sections; consortium, funding,
    affiliation and conflict-of-interest text in the body);
  - SAME_WORK_OR_NOTICE 13 (mostly conference abstract books whose record lists no authors);
  - SELF_OR_GROUP_REUSE 9;
  - QUOTATION 7;
  - OTHER_LEGIT 7.
  Precision is flat across word thresholds (0.49-0.55 for 150-500 words), so a threshold change cannot fix it.
  FREEZE_P2 P2.3 is triggered (p < 0.60).
- 2026-12-12, amendment A6 = P150v2 (declared here BEFORE computing it; one combined rule, no variants
  tried). P150v2 is P150 with three changes:
  (i) a pair counts as UN only if r has >= 1 parsed author and neither q nor r has a JATS article-type of
      meeting-report, abstract, or supplement-like type, and neither title matches
      /abstracts?|proceedings|congress|meeting|symposium|supplement/i;
  (ii) a counted run's tokens must be covered by matched sampled fingerprints with df <= 5 (near-unique text)
       instead of df <= 50; tokens covered only by fingerprints with df in 6-50 are removed as in A1;
  (iii) Q paragraphs matching /(this (work|study|research) was (supported|funded)|grant (no|number)|
       conflicts? of interest|competing interests?|the authors declare|on behalf of|consortium|
       working group|department of|university|hospital)/i in their first 200 characters, with fewer
       than 80 words, are dropped as front or back matter leaking into the body.
  Evaluation:
  - P150v2 is re-scored on the phase-1 referee sample (in-sample; reported as such);
  - its recall on C1 and C2 is reported;
  - phase-1 rates are reported under both P150 and P150v2;
  - the independent check is the phase-2 referee sample (FREEZE_P2 P2.3).
- 2026-12-12: phase 2 runs as 20 chunks of 50k (one fetch file each): the memory guard kills single processes at ~12-13.6 GB, and a 100k index build peaked at 13.6 GB. Same method.
- 2026-12-12: classify.outcomes skips pairs whose source metadata could not be fetched (cat NOMETA); they are counted in each chunk's category table. Pilot and Q2 chunks 0-3 had none.
- 2026-12-12 (coordinator request): results will report NOMETA pairs with cov_nm >= 150, overall and per field. If they exceed ~1% of flagged pairs, an upper-bound P150 that counts them as UN and r_earlier is reported next to the main rate.
- 2026-12-12: df workers return sparse (index, count) per block instead of a dense 24M int32 array (chunk 4 df pass died at block 61/96, broken pipe after the parent was killed). Identical df on the 40-shard test.
- 2026-12-12, P2.2 ROR name-match validation, on 3,699 phase-1 papers with an embedded ROR ID:
  - coverage 0.881 (3,258 matched);
  - precision 0.851 (2,771 correct): BELOW the 0.90 gate, so this is a FAILED check;
  - errors: 346 match a different record in the same country (department or sub-unit labels such as
    "Molecular Microbiology" or "Institute of Food and Agricultural Sciences", and affiliated hospitals),
    141 a record in a different country.
  As frozen, institution tables use embedded ROR IDs only. Name matching is not used for institutions or
  for the country fallback. Not retuned.
- 2026-12-12: rescore_v2 keeps only the q and qtok entries of pairs being rescored (peak 11.7 -> 7.6 GB; chunk 14 v2 outcomes byte-identical). Chunk 14 was killed once at the old peak.
- 2026-12-12 18:43 (commit time), amendment A7 = P150v3, after study-referee round 1 (REVISE). Declared here before any phase-2
  recomputation. Disclosed: on the phase-1 development sample I first ran the literal reading of A6(ii) (count only
  tokens directly under a matched sampled df<=5 shingle). It kept 10 of 85 pilot flags, and on the flagged pilot
  pairs it keeps a median 32% of the v2 coverage. With 1-in-8 sampling it drops about a third of every true copy,
  so a 150-word verbatim copy cannot reach 150. That contradicts P150's own recall control (C1, 150-word implants),
  so it is not adopted. A7 is one rule, frozen now:
  (i) text extraction: a paragraph whose normalised text is contained in an earlier paragraph of the same paper is
      dropped. prep_q visited nested <p> elements whose text the parent paragraph already contained; on the 260
      pilot v2-flagged pairs this alone moves 9 below 150;
  (ii) mixed support: within a matched run (gap <= 10), a matched token is removed only if every matched sampled
       shingle covering it has df > 5 (near-unique support wins; tokens between sampled positions are kept, as in
       A1). A run counts if it has >= 12 counted tokens AND contains at least one matched sampled shingle with
       df <= 5. This closes the referee's counterexample (an identical passage whose sampled shingles all have df 6
       scored 207 under the as-run code);
  (iii) A6(i) and A6(iii) unchanged;
  (iv) scope: UN, not same_work, r_earlier pairs with v1 cov_nm >= 100 (A7 can exceed v1 only where a token
       covered by a df>50 shingle is also covered by a df<=5 one). The scope is checked on phase 1 with no
       threshold, and the count of phase-1 flags arising from v1 < 100 pairs is reported;
  (v) the as-run P150v2 results are kept and reported as an exploratory screen ("P150v2-as-run");
  (vi) phase-2 pair referee: a new sample of 20 P150v3-flagged papers per field, seed 1213. Prompts show each
       counted run's Q text and the R text it aligns to (exact token alignment), not the v1 spans and a single R
       window;
  (vii) C1 and C2 are re-evaluated under P150v3 (C1: the planted pair's v3 coverage of the implant, A3
        definition; C2: P150v3 recall).
- 2026-12-12 18:55, correction: the A7 entry first said "~19:30"; the commit time is 18:43. Also from round 1:
  institution tables (phase 1 and phase 2) now go to private/, not results/. C1 under A7 (results/c1_planted_v3.json):
  149/150 verbatim, 116/150 edited (A3 definition). C2 under A7: 62/596 P150v3 (P150 73, P150v2 68).
- 2026-12-12 19:18, A7 results (phase 2, n = 998,260), before the A7 pair referee:
  - P150v3 flags 1,358 papers (0.136%), against 1,973 (0.198%) under P150v2-as-run and 3,142 (0.315%) under P150.
    Phase 1: 60 (0.120%), against 85 under P150v2-as-run.
  - Fields differ: chi-square 133.8, p = 2e-24, 18 non-overlapping pairs.
  - 1 NOMETA paper. 89 phase-1 control records recur as Q2 queries (4 flagged); excluding them gives 0.1356%.
  - 220 of the 1,358 flagged papers are flagged only through pairs where q and r share a publication year, where
    the month-level direction (and the December default for year-only dates, about 1% of query papers) decides;
    excluding them gives 1,138 (0.114%).
- 2026-12-12 19:44, study-referee round 2: VERDICT REVISE, two FATAL items, both about claims rather than numbers (all
  rates, CIs, the weighted estimate and sensitivities reproduced; no reported P150v3 coverage exceeded the
  referee's independent ceiling in 220 pairs). Responses:
  - Headline recast as an operational screen. "Likely an undercount" is withdrawn: the net direction of error is
    unknown. P150v3 is described as a post hoc endpoint, conditional on candidate retrieval, A2 reachability and
    the v1 >= 100 gate (28 of 1,550 qualifying pairs scored above v1; two records rose from below 150).
  - The literal-A6 rationale is corrected: for an isolated 150-token copy with independent 1-in-8 sampling, it
    covers about 95 tokens in expectation and reaches 150 with probability about 1e-8. Rare, not impossible.
  - C1 is re-evaluated retrieval-inclusive and implant-specific (code/eval_c1_v3b.py): verbatim 147/150, edited
    103/150. FAILED; the verbatim arm is reported as failed per FREEZE section 8. Only 22 of 300 implants are >= 150
    tokens, so C1 does not test the 150 threshold. The known-donor v3 C1 (149/116) is superseded. No v2 C1 exists.
  - The pilot sample release drops the DOI and Release Date columns; SHA256SUMS added for the released samples
    (the hash on line 3 of this file is the original pilot file, before columns were removed).
