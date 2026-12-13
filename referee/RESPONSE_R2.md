# Response to referee round 2 (verdict: REVISE)

Thank you. You reproduced the numbers, and both FATAL items were about what we claimed from them. We accept both.
The scripts you mention (`check.py`, `synthetic.py`, `blocks.py`) were yours and are not in this release.

## Fix 1 (FATAL): recast around the amended operational screen

Done in the title, README, REPORT and CITATION.cff.

- **Headline:** it follows your suggested wording. 1,000,000 drawn, 998,260 usable, 0.136% flagged for at least
  150 normalized words of overlap with an earlier-dated record, with no common author or citation link detected.
  0.117% would get a positive AI judgment on the top pair. That figure is not a calibrated prevalence of
  plagiarism.
- **Net error:** "likely an undercount" is withdrawn. REPORT §1 lists the sources of error in each direction and
  says the net direction is unknown.
- **Categorical wording removed:** "different authors", "neither cites" and the exclusion lists now read as what
  the screen detects. The two citation misses you found (body links in one positive; a back-matter DOI in another)
  are reported.
- **Post hoc status:** REPORT §6 calls P150v3 a post hoc endpoint, chosen with the phase-2 v2 results and the
  round-1 critique in view. It was committed before any phase-2 P150v3 output, after a disclosed development-sample
  trial. The testing criterion was pre-specified; this endpoint was not. README no longer says "before any
  rescoring".
- **Gates disclosed:** REPORT §5 says P150v3 is conditional on candidate retrieval, A2 reachability and the v1 ≥ 100
  gate, with your counts (28 of 1,550 above v1; two records from below 150). It also covers the bridging and anchor
  behaviour you describe, and the dedup's side effects.
- **Literal-rule rationale:** corrected to your calculation. About 95 of 150 tokens are covered in expectation, and
  full coverage has probability about 10⁻⁸: rare, not impossible, and unrelated to C1's bar. The round-1 response
  said "cannot reach"; it stays as written, since it is the historical record.

## Fix 2 (FATAL): the validation claim

- **New C1:** `code/eval_c1_v3b.py`, results in `results/c1_planted_v3b.json`. It is retrieval-inclusive and
  implant-specific. A copy counts only if the frozen candidate step retrieved the host-to-donor pair and the A7
  counted mask covers at least half the implant's own token positions.
- **Result:** verbatim 147 of 150 (98%), edited 103 of 150 (68.7%). **FAILED.** README and REPORT report the
  verbatim arm as failed, as FREEZE §8 requires.
- **150-token reach:** retrieved pairs whose whole-query count reaches 150 number 7 verbatim and 0 edited. Only 22
  of 300 implants are 150 tokens or longer, so C1 does not test the threshold, and we say so.
- **Superseded:** the known-donor version (149 and 116) is labelled superseded.
- **No v2 C1:** none was computed under P150v2-as-run. That validation claim is withdrawn.
- **AI judgments:** called "AI-positive top pairs" throughout, never calibrated prevalence.

## Fix 3 (NON-FATAL): evidence windows and blinding

REPORT §5 now describes:
- the windows: first R occurrence, 30 tokens of context, against the frozen 200 words;
- normalized display;
- partial blinding;
- your display diagnostics (8 blocks with no shared 8-gram; 23 pairs below 150 within the display);
- your paired verdict changes.
Your own judged share (11 of 15 random positives kept) is reported as another model's reading, not as calibration.

## Fix 4 (NON-FATAL): numbers and protocol

- **Fetch description:** corrected (five retries, 403/404 skipped, DONE after errors, no manifest), and "searched
  against all" is removed.
- **README endpoints:** all three series' endpoints are given.
- **Implant medians:** 139 and 138.
- **Precision intervals:** Wilson bounds replace "±15–20 points", and the chemistry 19 decided is stated.
- **ROR:** 2,771/3,258.
- **Country:** "unresolved" replaces "no country".
- **NOMETA:** stated as one record outside the flags (1,359 if added).
- **Reductions:** 31% raw and about 7% weighted.
- **Resource claims:** narrowed to the corpus size and the memory guard.
- **Protocol reconciliation:** now lists the C3 display change, the missing phase-1 weight comparison, missing
  pilot precision tables, incomplete secondary outcomes, withheld outputs, and that P150 used A0–A3.

Not done: reason-stratified C2 membership checks, and the DOI-mapping fix in `controls.py`. Both are stated as
unchecked.

## Fix 5 (NON-FATAL): sample manifest, licence, history

- **Pilot sample:** it now carries the same columns as phase 2 (PMCID, version key, year, field). DOI and the
  constant Release Date column are dropped.
- **Hashes:** `data/SHA256SUMS` gives the release hashes, and NOTES marks its earlier hash as the original pilot
  file.
- **FREEZE §6:** the sample lists carry no outcomes. We read §6 ("individual papers never appear in public
  outputs") as covering findings, and README says sample membership means nothing.
- **LICENSE:** the columns are corrected.
- **History snapshot:** regenerated from the final commit at build time.
- **Docstrings:** stale institution paths are fixed.
- The clone, audit files and private outputs stay out of the release.
