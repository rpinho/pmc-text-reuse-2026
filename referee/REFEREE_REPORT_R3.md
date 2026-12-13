# Independent scientific referee report, round 3

## Executive assessment

**Accept with edits as an exploratory study of screen yield. Both round-2 FATAL findings are resolved.** The supplied records support 1,358 flags in 998,260 usable records from a million-record draw, or 0.13604% (Wilson 95% CI 0.12900–0.14346%). Field weighting gives an estimated 0.11668% of usable records with a flagged, AI-positive top pair (conditional 95% interval 0.10771–0.12565%). The field differences reproduce. The study establishes neither a plagiarism prevalence nor the direction of net error. The revised title and central interpretation respect that distinction.

The new planted-copy evaluation requires candidate retrieval and counts matches within a located implant. It reports 147/150 verbatim and 103/150 edited recoveries. The edited condition fails, so the authors correctly label the verbatim arm failed. This measures half-implant recovery, with no validation of the full 150-token decision. The main remaining corrections concern the retraction comparison, partial blinding and approximate displays, geographic coding, and precision in reporting the methods and history. I find no remaining release-blocking issue for the narrow claim.

## Scope and evidence

I read the public texts, both prior reports and responses, the scripts and all results, including machine checks of every CSV. I compared the clone and public release, examined the requested git log with statistics and ISO dates, joined both draws to the private outcomes, reconstructed the amended flags and sample and checked the prompts. Pair numbers below are one-based data rows of the new verdict file. No individual finding should be published.

This is an audit from the supplied records. I did not repeat the corpus search, the earlier referees' public article downloads, or a literature search. I lack the underlying frequency arrays, inventory and successful-fetch manifest, control truth, complete pair metadata and affiliation records. I distinguish earlier checks from my own below. My scripts are in `_referee_audit/` and should stay private. I used the requested Python environment and nice invocation. The system denied the priority adjustment. The main check peaked at about 1 GB.

## (a) Round-2 requirements

| Item | Status | Evidence and disposition |
|---|---|---|
| 1. Operational endpoint | **DONE. FATAL resolved.** | README, REPORT §§1, 5–6 and CITATION now describe detected links and a post hoc screen. The net-bias claim is gone. The earlier gates, pilot trial, nonzero probability of full literal coverage and citation misses are disclosed. Minor categorical shortcuts remain below. |
| 2. Validation | **DONE. FATAL resolved.** | The replacement C1 requires retrieval and implant coverage, reports threshold reach separately, supersedes the direct-donor result and declares the protocol failure. The v2 validation claim is withdrawn. The AI estimate is explicitly restricted to top pairs. |
| 3. Evidence and blinding | **PARTLY.** | REPORT §5 discloses partial blinding, shorter context and the main display failures. §6 gives the repeated-pair comparison. The summaries still say blind, and the display description omits several qualifications. Human adjudication, all-pair review and joint uncertainty remain future requirements for calibration. |
| 4. Numerical and protocol accounting | **PARTLY.** | The principal results, time endpoints, gate sensitivities, field intervals, country totals and deviations are much improved. C2 mapping and provenance, a few numerical details and the distinction between frozen and amended analyses remain incomplete. |
| 5. Public release | **DONE for the release as scoped.** | Both samples now match the licence description and hashes. The history includes the final builder commit. Institution outputs are private and the workflow is expressly an outline. Operational caveats below still matter for anyone rerunning it. |

### Chronology

The public history matches all 21 commits in order. Both freezes match the first committed versions byte for byte. Local times are UTC−05 in December 2026.

| Date and time | Commit | First recorded event |
|---|---|---|
| Dec 11 20:49:16 | 5b00e11 | Pilot freeze, field rules, initial prior work |
| 21:04:55 | da62904 | A0–A5 and pipeline |
| Dec 12 09:50:21 | 6901832 | Pilot v1, C1 and C2 |
| 09:51:09 | 0254865 | Phase-2 freeze |
| 09:53:25 | 89dac75 | Pilot 61/123, precision gate and A6 |
| 09:56:11 | d497d89 | Pilot v2 and in-sample precision |
| 17:18:04 | 6d213da | Chunking and failed ROR validation |
| 17:54:17, 18:04:15 | cee626f, ed13697 | Phase-2 v1/v2 tables, then judgments and geography |
| 18:43:20 | 1036027 | A7, rescoring code and disclosure of literal pilot trial |
| 18:52:33, 18:52:37 | b4edb08, de7d48e | Direct-donor C1, C2 note, evaluation scripts, then tracking of draw and preparation code |
| 19:18:14 | 656a6ac | First phase-2 v3 aggregate tables |
| 19:27:22 | dd440fa | New judgments and weighting, country summary and round-1 response |
| 19:44:46 | 59a2619, 6fae55a | Round-2 response, C1 v3b code and result together, then builder inclusion |

A7 predates committed phase-2 v3 results and follows inspection of v2. The original diff already disclosed the 10/85 trial. The local unsigned history cannot establish when data were first inspected or outputs generated. The new evaluation is a retrospective correction under the earlier recovery criterion.

## (b) C1 audit

**Yes for candidate retrieval. Yes for the located token sequence, subject to a splice-location assumption.** In `controls.py` each synthetic query has three paragraphs with the implant in the middle. `index_r.build` includes these controls. The hits pass filters to document frequency ≤50. `align.cand` deduplicates query, source and fingerprint triples, requires four distinct fingerprints and removes self matches. `align_pair` retains even zero-coverage candidates in `aligned.pkl` when shingles exist.

In `eval_c1_v3b.py` lines 20 and 68–84, direct donor access computes a mask but cannot confer recovery. The exact query–donor key must be in that alignment file. A located sequence must have at least half its positions covered in the mask slice. The mask follows A7's rare-over-common rule, gap merging, leak mask, 12-position minimum and rare anchor. I compared the extracted functions on 1,000 synthetic randomized inputs with all labels non-methods. Every mask sum agreed with `cov_v3`.

| Condition | Located | Retrieved | Retrieved and half covered | Implant ≥150 | Retrieved and whole host ≥150 |
|---|---:|---:|---:|---:|---:|
| Verbatim | 150 | 147 | 147 (98%) | 9 | 7 |
| Edited | 150 | 121 | 103 (68.67%) | 13 | 0 |

These figures in `c1_planted_v3b.json` are internally consistent. Of 47 edited misses, 29 fail retrieval and 18 more fail the coverage requirement. The minimum successes were 143 and 120. The joint failure is unambiguous. The superseded whole-host figures of 149 and 116 are consistent with the stricter counts. I could not rerun the 300 controls.

Three limits matter. First, `locate` returns the first exact token-ID sequence after deduplication. In a duplicated synthetic sequence it returned position zero for an implant at 150. All 300 were located, but uniqueness is unreported. Carry the splice coordinates through deduplication or verify one occurrence each. Second, matches elsewhere can support retrieval, run length or anchoring, though they add no positions to the sliced numerator. The donor match can be anywhere in that document. Third, synthetic queries lack metadata and have no methods labels. C1 bypasses A2, the v1 ≥100 gate, XML exclusions and pair classification. It tests candidate retrieval plus A7 coverage. The 7 and 0 are whole-host counts. They cannot estimate end-to-end sensitivity. The JSON median coverage fractions also include unretrieved hosts.

## (c) Numerical and textual audit

### Independent reconstruction

* The samples contain 50,000 and 1,000,000 unique, disjoint PMCIDs. Pilot strata have 5,000 each. Usable records join one-to-one, with matching phase-2 years and fields. Pilot v1/v3 counts are 129/60 of 49,954. The pilot v2 table sums to 85. The v3 pilot test gives p = 0.007711. The four highlighted fields rank first, second, third and fifth by pilot rate, consistent with “near the top.”
* Phase 2 has 3,142 v1 flags and 1,973 saved v2 flags. Of 15,568 rescored pairs, minimum v1 score 100, 1,550 pass the exclusion and v3 threshold tests. Their distinct queries equal the entire private v3 flag set. There are 139 with multiple eligible sources. Exactly 28 pairs improve on v1 and two records enter from below 150 (137→152 and 145→150). Removing 89 recurring controls leaves 1,354/998,171 or 0.135648%.
* The ten classified fields give Pearson χ²(9) = 133.81005, p = 1.9496 × 10⁻²⁴ and 18/45 disjoint Wilson pairs at full precision. The four-field and six-field rates are 0.19634% and 0.09439% raw, 0.16234% and 0.07881% weighted. Including F00 in the comparator gives ratios 1.711 and 1.614. This is descriptive heterogeneity under an independence approximation.
* Seed 1213, sorted within-field draws, highest eligible score and lexicographically largest source on ties reproduce all 220 choices. Prompt keys, fields and scores agree. I recover 185/219 positives, 11 standard, 11 attributed, six other, six group and one unsure. Earlier counts are 61/123 and 150/219. The sample share is 84.475%, the flag-weighted share 85.772%. Summing field flag counts K times decided fractions p gives 1,164.78 estimated positives. With m decisions per field the conditional variance sums K(K−m)p(1−p)/(m−1) and divides by N². I recover the executive figures, one in 857 and 0.116458% treating unsure as negative.
* All primary field counts, raw limits, weighted rates and all 33 displayed year rates agree with the tables. I reconstructed unrestricted years from records. The restricted totals of 372 and 727 agree with round 2. The 220 same-year-only flags, 1,138 remaining and 24 year discrepancies depend on round 2's external date reconstruction. The 120 sorted country rows total 760,811, minimum 103. The summary reconciles 234,976 unresolved and 2,473 suppressed, 77,710 recognized ROR records and the 314/289/2 institution summary. The validation fraction is 2,771/3,258. I found no count-derived rate or Wilson arithmetic failures in the outcome CSVs.

### Remaining mismatches and qualifications

1. **Scope and timing.** README still says each record was searched against the 9.43M listed. Say the usable queries were searched against the successfully indexed portion of that inventory. In REPORT §5, `fetch_r.py` makes five outer attempts, with separate adapter retries, skips 403/404 and discards an entire temporary shard on persistent error. DONE can still be written. §7's “all R shards” means all available shards. Use “before the first committed output” for A7 and phase 2. The test criterion and recency designs were specified in advance. README's “three pre-registered series” overstates registration of v3 itself. The prior-work file also has explicit post-data additions. Only R1 and R2 are in the supplied public referee directory so far.
2. **Measurement.** Both summaries should say normalized query token positions outside sections *labelled* methods. Abstract paragraphs bypass section checks, R includes its header and references, and `fp.py` uses ASCII a–z runs of length ≥2 after normalization. Paraphrase has no separate detector here. Edited or paraphrased material can still contain exact matches. REPORT §5's categorical removal list describes intended filters. Quote handling is limited to specific double quotes within a paragraph and 3,000 characters. Some captions and abstract material survive. The leak regex searches anywhere in the first 200 characters of paragraphs under 80 whitespace words.
3. **Alignment and metadata.** A2 fetches source metadata for v1 non-methods ≥50, total ≥150 or fraction ≥0.20. “No metadata path” obscures this score filter. Candidate retrieval precedes deduplication. Scoring uses matching 64-bit shingle hashes anywhere in one source, without checking ordered passage alignment. Count retained matched positions only. Unsampled positions can survive, and new hashes absent from the old index supply neither common nor rare support. Deduplication can change boundaries and increase scores, contrary to the original NOTES A7(iv) explanation. Citation matching scans selected tags throughout back matter, beyond reference lists. ORCID comparison requires a retained surname. Only the source must have a parsed author. Four reviewed queries have empty author displays. Nonnumeric months also default to December. Same-work and meeting exclusions are heuristics.
4. **Evidence and uncertainty.** Replace “blind” in both summaries with “partially blinded,” and qualify the README interval as conditional on fixed flags and model labels. Twenty is the draw size, with 19 chemistry decisions. REPORT §5 overstates both alignment and punctuation loss. See (e). The earlier pilot and v2 displays used up to three v1 spans and one source window, also departing from C3. The prompts supplied only the starting query label and capped author lists. The pooled C3 Wilson interval is still missing for v3. The unsure exclusion assumes an ignorable missing decision.
5. **Numerical detail.** In REPORT §2, 14/20 gives 48.10–85.45%, rounding to 48–85%, not 48–86%. The other field bounds agree. In §5, remove or substantiate the pooled implant median of 139. The two arm medians 139 and 138 do not determine it. In §1 the weighted reduction from 0.126234% to 0.116681% is 7.57%, better reported as 7.6%. The raw drop is 31.17%. The old `q2_precision.csv` ALL value 0.136% uses a pooled fraction and rounded rate, so it cannot reproduce the weighted comparison. Label that column and give the design-weighted baseline. The historical pilot v2 file's three disjoint interval pairs become four at full precision, without changing the gate.
6. **Interpretation of changes.** REPORT §6 says A6 kept only near-unique text. That was the intention. The implemented veto permitted unsupported positions and runs. The literal 95-token expectation and roughly 10⁻⁸ probability apply to an isolated 150-token sequence under independent sampling with all shingles rare, before further run filtering. Distinguish whitespace words. The raw change reflects a new rule. The weighted change also includes a new draw and prompts. Prefer “consistent with” to assigning part of the precision rise to removing weak matches. Old labels survive differentially but cannot identify causal contributions.
7. **C2.** Both lead summaries narrow 10.4% incorrectly to PMC text-plagiarism retractions. It is the authors' reported 62/596 for usable, DOI-mapped text **or article** plagiarism controls. It measures a hit anywhere. The result file verifies 73 v1, 113 v1-or-CI and 111/492 duplication hits. It lacks the 68 v2 and 62 v3 breakdowns. The private file has 76 v3 flags among 1,084 non-query controls without reason labels. Four overlapping memberships would reconcile 1,088 controls, but membership cannot be checked. In `controls.py` missing DOIs can match after string conversion and later duplication rows can overwrite plagiarism at paper level. This is a known code risk with unknown numerical impact.
8. **Geography.** Both documents overstate first-author linkage. `prep_q.parse_meta` can fall back to the first available affiliation. The country element must resolve, and the ROR must be recognized. The ROR check requires affiliation text and caps labels at 20 words. The reported rates measure flags among assigned records, influenced by deposit mix. They do not directly measure which journals deposit. See (e).
9. **Protocol and support.** REPORT §7's “done as frozen” conflates original designs with A3 controls, amended endpoints and a replacement evaluation. A3 also broadened duplication reasons. AU150 and DUP ignore direction. The one NOMETA addition is restricted to queries with a missing-source pair at v1 ≥150. The JSON ratio is relative to the flag count, and UB150v3 is no general upper bound. The pilot “no gate” check retained A2. Its below-150 result, the literal trial, exact inventory and engineering equivalence lack independent logs or tables. The memory guard is approximate, with NOTES reporting 12–13.6 GB and killed processes. The study appropriately lists the missing coverage, adjusted phase-2 analysis, weight comparison and other omissions. No additional primary numerical conflict emerged.

## (d) Public release hygiene

Both entries pass SHA-256 verification from `data/`. Both files contain exactly Year, PMCID, field and s3, with matching key stems and no missing values. NOTES distinguishes the original pilot hash. The public results match the clone. Public code differs by builder omission and substitution of portable paths in three scripts. I found no private prompts, case texts, flagged lists, linked verdicts, institution tables, credentials, absolute local home paths or symlinks in the designated release. Public credits identify the study creator. The licence distinguishes original contributions and external processing. I did not audit individual rights.

The unlabelled samples identify papers, a literal exception to FREEZE §6. README explains their meaning. Record that exception in §7 too. Continue to distribute only the clean public selection. The clone and its history contain withheld outputs. Include this review if claiming three rounds in the public folder.

The outline is candid but still uses inconsistent PF_DIR roots (`controls.py` versus `sample_q2.py` and `rfield.py`). To reuse the draw, decompress the phase-2 CSV in a working copy and skip resampling. Create private directories, propagate pass and parallel worker failures, and invalidate stale cached jobs on reruns. Guard missing/error objects in `ror_match.py`. The 140 GB/day/18-core comment in `run_all.sh` lacks support and leaves little room beyond the corpus. The model wrapper, upstream snapshots/builders and several aggregate production steps remain absent. Released IDs allow reuse of a draw, not independent verification of its random selection.

## (e) Additional checks

I retokenized the marked regions in all 220 prompts and counted query positions supported by an eight-token sequence in the corresponding marked source region. Of 1,199 blocks, 357 are identical after normalization. Eight in rows 22, 35, 66, 159 and 176 share no such sequence. Twenty-three pairs, 18 positive, fall below 150 displayed positions. **In 58 pairs, including 50 positives, this display count falls below the recorded score**, even permitting methods. This is evidence loss in the presentation. It does not invalidate full-source scores. Round 2 found no violations of its all-rare full-text ceiling.

In `referee_q2_v3.py` lines 59–95, within-paragraph slices preserve intervening characters, while cross-paragraph segments collapse to tokens. I found digits or comma, period or semicolon in 884 marked query and 1,110 source regions. Long dispersed source windows can be replaced by a median-centered window. Runs are shown longest first with a 1,600-query-token stopping rule. Markers can span gaps and vetoed text. There are 123 methods-labelled blocks. The prompt's word-for-word description is too strong. I reproduced 113/150 old positives and 35/69 decided negatives surviving, and 31 retained positives plus five of seven standard-to-positive changes across 42 repeated pairs.

I inspected normalized excerpts for ten additional rows before looking up their labels and explanations. Rows 9, 37, 133, 171 and 219 are persuasive narrative leads. Row 53 shows substantive similarities despite incomplete displayed support. I would leave 68 and 117 unresolved because templated reporting is plausible. Row 14's standard label is defensible and row 92's name-variant explanation warrants checking. This convenience check cannot establish identity, priority, citation absence or prevalence.

I also tested the actual country lookup on synthetic US address endings. VA 22903 maps to the Holy See, NC 27710 to New Caledonia and MD 20892 to Moldova. The corresponding public groups have 353, 859 and 1,373 records. This demonstrates a mechanism, without estimating the number of errors. Validate or suppress ambiguous fallback assignments before interpreting individual country codes.

## Remaining required fixes

1. **NON-FATAL** — Correct the two C2 summaries. Supply a reason-level mapping flow, exclude missing DOI keys, implement paper-level precedence and report the effect, or withdraw the unchecked v2/v3 control percentages from headline use.
2. **NON-FATAL** — Apply the measurement, blinding, registration and uncertainty qualifications in (c) consistently. Correct the field interval, pooled median claim, reduction comparison and legacy table labels. Describe C1's boundaries and check splice uniqueness.
3. **NON-FATAL** — Document the actual display behavior and limits on attribution, and present the precision change descriptively. Retain the restriction to AI-positive top pairs.
4. **NON-FATAL** — Label geography as provisional coded affiliations, disclose fallback linkage and validate ambiguous codes or withhold affected comparisons.
5. **NON-FATAL** — Reconcile the remaining protocol exceptions and reproducibility notes, include the final review in the release history, and keep private materials excluded.

VERDICT: ACCEPT_WITH_EDITS
