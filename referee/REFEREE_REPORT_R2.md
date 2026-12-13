# Independent scientific referee report, round 2

## Executive assessment

**The amended screen yield is reproducible from the supplied records. The interpretation still needs revision.** I recovered 1,358 flags among 998,260 usable records (0.13604%, Wilson 95% CI 0.12900–0.14346%) and a field-weighted top-pair AI-positive yield of 0.11668% (conditional 95% interval 0.10771–0.12565%, about 1 in 857). The field test and both time checks reproduce. All 220 reviewed pairs fit independently reconstructed coverage ceilings. The original nested-paragraph example is fixed.

A7 was committed before recorded phase-2 v3 results and disclosed the rejected pilot trial. It is a defensible new exploratory rule chosen after the earlier phase-2 results. The literal rule makes full coverage of an isolated 150-token copy extremely unlikely, mathematically possible, and irrelevant to the half-implant control threshold. The new control bypasses retrieval and counts matches outside the implant.

The evidence shown to the model is substantially better. I retained 11 of 15 randomly selected model positives as substantive leads. The displays still omit some matches and attribution evidence. Neither the direction of net prevalence bias nor the claim of different, mutually unciting authors is established. Release should wait for correction of the headline and validation claims. A descriptive screen study is viable without human adjudication if its claims stay within those limits.

## Scope

I read the two prior referee documents, public texts, scripts and tables, checked the working history and used the private outcomes, pair list, prompts and verdicts. I retrieved versioned XML and text from [PMC on AWS](https://pmc-oa-opendata.s3.amazonaws.com/) for individual checks. Pair numbers count data rows from 1 in the new verdict CSV unless marked old. I did not have the full corpus, original frequency arrays, fetch manifests or control truth file. I cannot certify search completeness, exact rarity or the original sampling universe. Scripts and downloads in `_referee_audit/` must stay private. I used the requested Python invocation. The sandbox denied the priority change.

## (a) Round-1 requirements

| Fix | Status | Evidence |
|---|---|---|
| 1 | PARTLY | A7 is dated, the all-common example fails as intended, containment dedup works, v2 is retained and v3 tables are supplied. The search remains restricted by earlier filters. The unrestricted pilot check is asserted without output. C1 changed its evaluation procedure. |
| 2 | PARTLY | The lower-bound claim is withdrawn, the collection is identified and the edited control is marked failed. The headline still asserts true author and citation status and likely net undercount. The frozen instruction to label the verbatim arm failed remains unmet. A7 C1 does not supply the missing v2 test. |
| 3 | PARTLY | Seeded top-pair selection, ties, field weights, conditional uncertainty and unsure sensitivity check out. New windows improve evidence but are inexact. Human validation, all-pair decisions and joint uncertainty remain absent. The narrower algorithmic interpretation is available. |
| 4 | PARTLY | The licence is replaced, institution outputs go to private paths, and the workflow is called an outline. Public pilot columns still contradict README and LICENSE. The public sample hash needs clarification. |
| 5 | PARTLY | Year table, ordering, reciprocals, country counts, sensitivities and deviations have improved. Control provenance, pilot outputs and the promised protocol accounting remain incomplete. The response claims a NOMETA wording fix, but the manuscript omits the finding. |
| 6 | PARTLY | Post hoc grouping, F00 comparison, time restraint, institution gate and added literature are appropriate. No field coverage, journal sensitivity or geographic validation is supplied. Disclosing omissions helps. |

## (b) History and A7

The requested git log shows the following local sequence (UTC−05). The freezes match their first commits byte for byte.

| Date and time | Commit | Event |
|---|---|---|
| Dec 11 20:49:16 | 5b00e11 | Initial freeze and field rules |
| 21:04:55 | da62904 | A0–A5 and pipeline |
| Dec 12 09:50:21 | 6901832 | Pilot v1 tables and controls |
| 09:51:09 | 0254865 | Phase-2 freeze |
| 09:53:25 | 89dac75 | Pilot 61/123, gate fired, A6 declared |
| 09:56:11 | d497d89 | Pilot v2 |
| 17:18:04 | 6d213da | Chunk code and failed ROR gate |
| 17:54:17 and 18:04:15 | cee626f, ed13697 | Phase-2 v1/v2 tables, then judgments and geography |
| 18:43:20 | 1036027 | A7 and rescoring code |
| 18:52:33 | b4edb08 | A7 C1, C2 note and evaluation scripts |
| 19:18:14 | 656a6ac | First committed phase-2 v3 aggregates |
| 19:27:22 | dd440fa | Weighted results, response and manuscript |

The original A7 diff already reports 10 of 85 pilot flags retained by the literal trial, median coverage ratio 32% and nine of 260 pairs lost to dedup alone. This is candid disclosure. No trial code or output verifies these numbers. The approximate 19:30 and 19:45 entries were corrected to commit times in b4edb08 and d787a1c. The log supports precedence over **committed** outputs only. README's “before any rescoring” contradicts the pilot disclosure. The public log omits the final builder-only commit 3478870.

A1's negative mask and A6's “only” clause motivate rare support winning a tie. Allowing unlimited unsampled matched positions if one rare fingerprint occurs anywhere in a run changes A6's affirmative token requirement materially. Both the earlier phase-2 outcomes and round-1 critiques were known. Describe A7 as a post hoc endpoint fixed before the recorded rerun. The testing criterion was prespecified. This outcome was not.

For 150 isolated normalized tokens there are 143 shingle starts. Under independent 1/8 sampling of distinct, all-rare shingles, expected covered tokens equal the sum of 1 − (7/8)^m over positions with m covering starts, or 94.77. Full coverage requires both endpoints sampled and successive sampled starts at most eight apart. Starting with probability 1/8 at start zero and summing over preceding gaps g = 1…8 with weights (7/8)^(g−1)/8 gives about 1.22 × 10⁻⁸ at start 142. Deterministic sampling of repeats need not follow this model. In `synthetic.py` I constructed 150 tokens with 39 distinct sampled shingles covering all 150. Assigning all df 6 gives zero under A7. The practical concern is valid. The universal cap and alleged contradiction with C1 are false. Whitespace words and normalized tokens also differ.

## (c) Scoring and extraction

In `check.py` I used the package JATS preparation, leak expression and hash for sampling, independently deduplicated normalized paragraphs, matched actual eight-token tuples against complete R text and joined hits across at most ten missing tokens. I required a sampled hit and 12 kept matches before removing methods from the count. Treating every shared sampled hit as rare maximizes this score. My results agree with the all-rare implementation. All 220 pairs reclassified as earlier, UN and different-work under the code. Four queries had no parsed author.

**No score exceeded its ceiling.** 114 equalled it. Reported/maximum counts for rows 1–20 follow in order.

```
173/195 369/369 169/169 651/651 159/178 194/194 181/230 158/166 411/420 216/221
156/156 291/312 159/180 239/247 217/221 152/152 185/195 151/159 288/288 349/349
```

Across all rows the totals were 54,011 reported and 57,041 possible. In contrast, even waiving run minima, direct sampled coverage alone fell below 150 in 157 pairs including 137 model positives. Thus the choice matters.

Seventy-three queries contained nested body paragraphs. All 523 nonempty nested body paragraphs passing section checks were contained in ancestor text. The implemented filter dropped 577 paragraphs in 46 queries, changing ten ceilings. Old row 122 fell from 164 to 82 under the all-rare calculation. The filter also removes unrelated repeated substrings, even across sections. Deletion can create new boundaries and increase coverage (row 186, 251 to 252). No newly matched sampled hash outside the original query's sampled set appeared in my 220 checks.

In `rescore_v3.py` lines 45–70, a common-only veto, rare-start test and 12-kept minimum implement the stated mixed rule. Gaps, vetoed positions and leaked text can bridge a run. A rare anchor can lie entirely in a masked paragraph or methods, which also contribute to the minimum in the case of methods. Only the final count excludes methods. Unknown sampled hashes after deletion count as neither common nor rare. The pre-dedup index and candidate set remain in use.

The 15,568 supplied pairs start at v1 coverage 100. A2 had already screened metadata candidates, so even pilot MINV1=0 is conditional on reachability. Of 1,550 qualifying pairs, 28 exceeded their v1 scores. Two papers depended on increases from below 150 (137 to 152 and 145 to 150). No guarantee protects the 100 cutoff. Dedup also invalidates NOTES' claim that mixed support is the only way to gain. State these filters in Methods and either bound omissions or define the result explicitly as conditional on them.

## (d) Independent estimates

The public draws contain 50,000 and 1,000,000 distinct, disjoint PMCIDs. The private usable sets join one-to-one. All phase-2 field and year assignments match. Thresholding the unexcluded pair list reproduces exactly the flagged key set. Of 1,358 flags, 139 have multiple eligible pairs, including 23 sampled papers. I reproduced seed 1213 and all maximum-coverage choices with lexicographically largest source key breaking ties. All prompt keys, fields and scores agree.

| Field | Flags / usable | Raw % | Wilson 95% | Positive / decided | Weighted % |
|---|---:|---:|---:|---:|---:|
| F00 | 539 / 411683 | .13093 | .12034–.14245 | 18/20 | .11783 |
| F01 | 62 / 81546 | .07603 | .05932–.09745 | 18/20 | .06843 |
| F02 | 94 / 39944 | .23533 | .19236–.28787 | 18/20 | .21180 |
| F03 | 53 / 53772 | .09856 | .07537–.12889 | 14/20 | .06900 |
| F04 | 43 / 29910 | .14376 | .10676–.19358 | 18/20 | .12939 |
| F05 | 56 / 48985 | .11432 | .08805–.14841 | 18/20 | .10289 |
| F06 | 99 / 63693 | .15543 | .12770–.18918 | 16/20 | .12435 |
| F07 | 53 / 58793 | .09015 | .06893–.11788 | 16/19 | .07591 |
| F08 | 43 / 45423 | .09467 | .07029–.12748 | 16/20 | .07573 |
| F09 | 41 / 37799 | .10847 | .07997–.14711 | 17/20 | .09220 |
| F10 | 275 / 126712 | .21703 | .19287–.24420 | 16/20 | .17362 |

Excluding F00 gives Pearson χ²(9) = 133.81005, p = 1.9496 × 10⁻²⁴, 18/45 disjoint Wilson pairs at full precision. This is persuasive descriptive heterogeneity under the independence approximation. It cannot isolate field behavior from journal, source availability or error mix.

The sample has 185/219 positives (84.475%), 11 standard, 11 attributed, six other, six group and one unsure. For K flags, m decisions and positive fraction p per field, summing Kp yields 1,164.7816 estimated positives, or 85.772% of flags. Dividing by N gives 0.116681%. Summing K(K−m)p(1−p)/(m−1) and dividing by N² gives the reported normal interval. Unsure as negative gives 0.116458%. The interval assumes ignorable nondecision and fixed paper outcomes and labels. It excludes paper sampling, clustering and model error.

F02/04/06/10 give 511/260,259 versus 308/326,318 (0.19634% versus 0.09439%, 2.080×). Weighted rates are 0.16234% versus 0.07881% (2.060×). With F00 in the comparator, 847/738,001 gives 0.11477% raw and 0.10058% weighted, ratios 1.711 and 1.614.

Removing 89 recurring non-pilot controls removes four flags, leaving 1,354/998,171 (0.135648%). I obtained publication dates for all 2,892 distinct records in qualifying pairs using the package date parser on public XML. All pairs are earlier by that rule. Removing same-year pairs leaves 1,138 papers (0.11400%), losing 220. The inclusive 2015 cutoff and two-year gap leave 372 and 727. All 33 yearly counts reproduce. Twenty-four flagged queries have different JATS and table years. December imputation and version changes limit direction inference. Withholding a behavioral trend is appropriate.

## (e) Aligned evidence and my judgments

I checked all prompts computationally and read the marked material with verdicts for 27 cases, using token differences to suppress repeated text and checking context and XML where relevant. I sampled 15 positives with Python seed 404 and deliberately selected 12 other cases. I saw the verdicts. This is a second AI assessment subject to anchoring and selection bias.

* I retain rows 6, 27, 28, 30, 41, 105, 122, 124, 181, 203 and 208 as leads. Extended narrative sequences, parallel argument order, unusual shared phrasing or small substitutions across multiple blocks are persuasive. Row 41 needs further attribution checking. Row 124 mixes distinctive narrative and conventional reporting.
* I exclude row 1 as protocol wording. I leave 29, 155 and 200 unresolved. The similarity is real, but statistical or reporting templates and common upstream sources are credible. I would not infer direction from timing alone.
* I agree with exclusions for attribution in 17 and 51, technical or institutional conventions in 44, 78, 177 and 185, a roster in 191 and repeated generic strings in 66 and 75. Row 159 plausibly involves a name variant, supported by the full given names. I agree with uncertainty in 36. I mark 210 unsure. The first affiliations differ and similar procedures do not establish a common group.

That is **11/15 model positives retained**, 11/22 decided across my selected cases (50%), or 11/27 including uncertainties (40.7%). These are descriptive judgments about leads. They cannot recalibrate prevalence or verify 150 uncredited words.

In `blocks.py`, all 1,199 displayed blocks were recoverable from the public texts under the all-rare run superset. In 169 pairs the entire block sequence reproduced even before applying actual df. Each pair had some real shared eight-token sequence. Only 357 blocks were identical throughout after tokenization. Eight blocks in rows 22, 35, 66, 159 and 176 had **no** shared eight-token sequence between marked regions. Summing Q positions supported by an eight-token match in the corresponding marked R block, even including methods, gave fewer than 150 in 23 pairs including 18 positives. This diagnoses display loss. Full-text matches can lie elsewhere.

In `referee_q2_v3.py` lines 59–95, the first R occurrence of each hit determines a bounding window or a median-centered substitute. The prompt calls these word-for-word matches. Markers span gaps and removed positions. There are 123 methods-labelled blocks in 46 pairs. Only the starting Q label is shown. Context is up to 30 tokens per side, not the frozen 200 words. Cross-paragraph display loses punctuation, numbers and citation cues. The 1,600-token stopping rule is real, though the sole case reaching it (77) displayed all reconstructed runs. The model sees normalized names and initials up to 40, dates and a leading citation assessment. Blinding is partial.

I separately searched for source DOIs in full query XML. Positive row 98 contains four body links to R despite the negative detector result and the model's assertion of no citation. This does not resolve attribution of the precise passages. Row 73 includes the source DOI in back matter outside the parsed link types. These are concrete failures of categorical wording.

I reproduced the old 41/150 display diagnostic. Of the old reviewed pairs, 113/150 positives versus 35/69 decided negatives survive A7. Among 42 identical pairs reviewed twice, 31 positives stayed positive and five of seven standard judgments turned positive. Better selection and changed judging are both plausible. Sampling and model variability prevent attributing a particular gain to either.

## (f) Headline and controls

“Precision-weighted estimate of what the screen finds” is fair if precision means the model's top-pair positive fraction. “Not a proven lower bound” is appropriate. **“Likely an undercount” lacks evidence about net bias.** Out-of-corpus sources cause misses. Edited text and paraphrase partly change the target. False positives can outweigh missed cases at this low rate. Neither comparison measures that balance.

Suggested headline wording for both documents follows.

> In 998,260 usable records from a million-record PMC Article Datasets draw, an amended exploratory screen flagged 0.136% for substantial normalized text overlap with an earlier-dated record where it detected neither common authorship nor a citation link. Field weighting suggests 0.117% would receive a positive AI judgment on the highest-scoring pair (conditional 95% interval 0.108–0.126%). The frequency of uncredited copying and the direction of net error remain unknown.

C1 is the most consequential remaining methods discrepancy. In contrast to `eval_c1.py`, `eval_c1_v3.py` looks up known donors directly, skipping the four-fingerprint retrieval test and v1 gate. Its numerator covers the entire synthetic host against that donor. It never intersects the counted mask with implant positions. Therefore 149/150 and 116/150 describe known-donor whole-query scores reaching half the implant length. Only **7/150 and 0/150** reached 150 tokens even this way. The apparent verbatim improvement over 147/150 cannot be interpreted as improved retrieval. Both edited results fail. FREEZE §8 requires the arm to be labelled failed.

C2 is a positive-control yield among DOI-mapped usable retractions including article-level reasons. No check identifies the retracted passage. `controls.py` can map missing DOI strings to each other and overwrite a plagiarism label with duplication on another row. The 1,084 non-Q outcomes versus 1,088 memberships are consistent with four overlaps. There are 76 non-Q v3 flags across reasons. Without membership labels this does not verify 62 in the plagiarism group.

## (g) Numerical reconciliation and exceptions

I parsed every results table and checked count-derived rates and Wilson limits across the outcome CSVs. The public results match the clone. All primary field rows, year rows, headline rates, intervals, reciprocals (857 and approximately 796–928), judgment counts, p values, group ratios, direction and recurrence sensitivities match at displayed precision. The response's one-third reduction applies to raw flags (31.2%). The weighted estimate fell about 7.6% from round 1.

Pilot v1/v3 counts are 129/60 among 49,954, v3 χ² = 22.394, p = 0.007711. The v2 table sums to 85. Phase 2 gives 3,142 v1 and the saved 1,973 v2. Earlier 61/123 and 150/219 reproduce. The 120 country rows total 760,811, minimum 103. The summary supports 234,976 unknown, 2,473 suppressed, 77,710 recognized embedded IDs, 314 institutions, 289 zeros and maximum two. Validation precision is 2,771/3,258 = 0.851 among matches from 3,699 eligible. The C2 JSON supports 73 and 113/596 and 111/492.

Remaining numeric discrepancies or unsupported quantities in README and REPORT are as follows.

* The 998,260 are usable survivors. The uniform draw was 1,000,000. The 9,429,643 inventory target cannot substantiate “searched against all.” REPORT §7 says errors are not retried. `fetch_r.py` retries transient failures up to five attempts, skips 403/404, can discard a shard and still writes DONE.
* README's 0.19% and 0.07% endpoints apply only to the unrestricted series. The other 2016/2026 endpoints are 0.179/0.003% and 0.133/0.027%. All three comparisons point down.
* REPORT §5's single median 139 is unverified for the combined implants. Saved medians are 139 verbatim and 138 edited. Report both. The 99% and 77% arithmetic is correct with the narrower denominator and outcome above. The claimed invariant one-third loss and impossibility in §6 are wrong.
* “20 per field” describes draws. F07 has 19 decisions. The rough ±15–20 point description hides asymmetric intervals, e.g. 18/20 gives 69.9–97.2%. Show the Wilson bounds. ROR precision uses 3,258 decisions. Unknown country means unresolved, not necessarily absent affiliation.
* The pilot literal 10, v2/v3 C2 counts 68 and 62, and unrestricted pilot threshold sensitivity lack independently checkable results files. The first three are recorded in NOTES. No reason-stratified v3 control output is produced by the outline. The resource claims (12 GB cap, 140 GB disk, one day on 18 cores), exact inventory and engineering equivalence lack logs here. NOTES describes an approximate 12–13.6 GB guard. Budget space beyond the 135 GB corpus for caches, XML-derived data and 20 indexes. The seed and chunk sizes agree with code.
* The saved NOMETA count is one v1-reachable query outside v3 flags, giving 1,359 under that particular addition. The JSON ratio is relative to flag count. This is no general upper bound. REPORT §7 should also list missing pilot precision tables, incomplete secondary outcomes, changed C3 evidence, omitted comparison with pilot weights and withheld institutions. P150 itself used A0–A3.

I found no further numerical conflicts with the supplied results. Historical literature figures are consistent with the supplied prior-work account. This audit did not independently repeat its literature search.

## (h) Public release

I found no credentials, absolute local home paths, case texts, individual verdict lists or identifiable flagged pairs in the public scope. The study creator's name, ORCID, repository link and public handles are visible. The release is not author-anonymous. The replacement CC BY 4.0 notice distinguishes original contributions, third-party terms and external model use. I did not verify permissions for individual articles or external processing.

README and LICENSE say year and field only alongside IDs. Both samples also include version keys. The pilot includes DOI and a Release Date column containing “live” throughout. Its released SHA-256 is `3bb60bed3500a1ff715ab5837402414b24cc765e3e5b32b5d32da252204cde56`, different from NOTES after journal removal. Label the historical hash and provide release hashes. Explicitly reconcile unlabelled sample publication with FREEZE §6. Sample membership conveys no allegation. Keep the clone private, including its tracked institution table and history.

The outline still needs consistent PF_DIR conventions, private directory creation, explicit sample decompression if reusing the draw, failure propagation in the pass and parallel wrappers, and missing upstream builders and model wrapper. Institution paths in country script docstrings are stale. The active writes are private. A clean release directory and an allowlist are essential.

## Remaining required fixes

1. **FATAL** — Recast the title, README, REPORT and citation metadata around the amended operational screen. Remove categorical authorship, citation, exhaustive exclusion and likely net undercount claims. Distinguish the original protocol from the post hoc endpoint, disclose the v1 gates and correct the literal-rule rationale.
2. **FATAL** — Correct the validation claim. Report the failed arm, direct-donor control and 150-token results prominently. Supply retrieval-inclusive controls for claims about recovery, with implant-specific masks for implant coverage, and provide the missing v2 comparison or explicitly withdraw that validation claim. Do not describe model agreement as calibrated prevalence.
3. **NON-FATAL** — Describe actual evidence windows, incomplete masking and partial blinding. Report display failures and paired verdict changes. For future calibration use intact aligned text, reference checks, all eligible pairs and independent human adjudication with joint uncertainty.
4. **NON-FATAL** — Resolve the numerical and protocol exceptions in (g), provide control flow and reproducible aggregate sensitivities, correct DOI handling and document the effect. Retain field and geographic results as descriptive pending journal, coverage and location checks.
5. **NON-FATAL** — Correct the sample manifest, licence description, history snapshot and workflow caveats in (h). Keep all private and audit material outside publication.

VERDICT: REVISE
