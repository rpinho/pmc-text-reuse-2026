# Independent referee report

## Executive assessment

**The tabulation holds up. The headline does not.** I reproduced 1,973 flags among 998,260 records (0.19764%, Wilson 95% CI 0.18912–0.20655%), the ten-field test, the referee sampling and the field-weighted estimate of 0.12623% (1 in 792). The last figure estimates how often a selected match would receive a positive model judgment under the implemented screen. It cannot establish a lower bound on uncredited copying.

**The primary rule was implemented differently from the committed amendment.** I retrieved the public article files for all 220 phase-2 referee pairs. Even treating every shared sampled fingerprint as rare, 164 pairs could not reach 150 eligible tokens. Applying the run minimum raised that count to 176, including 125 of 150 model positives. Other pairs might qualify for the same papers. These counts cannot be used to correct the prevalence by multiplication.

The local chronology supports the gate and the prospective declaration of A6 after pilot feedback. The field differences are real differences in recorded flags. Their interpretation remains exploratory. Withholding the institution table and declining to infer a time trend were sound decisions. I recommend major revision with release blocked pending rescoring, credible validation and correction of the population, uncertainty and release claims.

## Scope and evidence

I read the public documents, scripts and results, checked the sample files, inspected the working history and compared the public results with the working copy. I used the private paper outcomes, verdicts and prompts. Row numbers below count phase-2 CSV data rows from 1, excluding the header. I checked individual versioned PMC XML and text files via the public AWS service. I could not repeat the full reference search, verify corpus completeness or reconstruct every eligible pair. Audit scripts and numerical checks are in `_referee_audit/` and should stay private. I used the requested Python invocation throughout. The sandbox reported that it could not change process priority.

## (a) Freeze and amendments

The requested git log, file contents and matching author and committer times support the following sequence, all UTC−05. The two public freezes match their respective first committed versions byte for byte. The pilot sample hash matches NOTES.

| Local date and time | Commit | First recorded evidence |
|---|---|---|
| Dec 11 20:49:16 | 5b00e11 | FREEZE, fields and initial prior work |
| Dec 11 21:04:55 | da62904 | Pipeline and A0–A5 |
| Dec 12 09:50:21 | 6901832 | Pilot tables, C1 and C2 |
| 09:51:09 | 0254865 | FREEZE_P2 including 0.60 gate |
| 09:53:25 | 89dac75 | Pilot referee 61/123 and A6 declaration |
| 09:56:11 | d497d89 | Rescore and pilot v2 results |
| 17:18:04 | 6d213da | Chunk code, ROR failure and notes describing work already run |
| 17:54:17 | cee626f | Q2 fields and years |
| 18:04:15 | ed13697 | Q2 precision, countries and institutions |

Yes for commit precedence, including A0–A5 before recorded outcomes. The pilot sample already existed. The unsigned record cannot establish when data were first seen, whether partial referee output was visible 136 seconds before the result entry, or whether alternatives were tried. P2 followed pilot outcome analysis. This is local pre-specification with adaptive development. There is no evidence here of a retroactive edit to either freeze.

The gate fired correctly. The manuscript honestly identifies the development sample and a separate validation draw. The pilot v2 figure is consistent with 54/79 retained decided pairs. At paper level 81 pilot referee queries survived, including one unsure and 54 positives. Pair retention cannot be recovered exactly from paper flags. Both random query selections reproduce from the seeds and sorted keys. The public samples contain 50,000 and 1,000,000 unique, mutually disjoint PMCIDs. However, 89 non-Q pilot control records recur as Q2 queries, four flagged, none among the 220 reviewed queries. Excluding these leaves 1,969/998,171. The samples share a reference corpus and referee method.

The field criterion and recency checks were specified. The exact low-gate weighting estimator was not. P2.3 specifies pilot weights in the high-gate branch and a comparison with pilot weights, whereas the published estimator uses Q2 judgments. The cluster is openly post hoc. The literal A6 rule, C3 evidence presentation and promised v2 C1 were not delivered. The reference coverage indicator, Q2 adjusted model, several secondary outcomes and field-by-country outputs, full pilot precision tables, figures and paraphrase/C5 work are missing or deferred. Disclose this in one protocol reconciliation. The sampling and preparation scripts for Q2 are absent from the clone's tracked code.

## (b) Independent estimates

I joined private outcomes to the public samples one-to-one, verified Q2 year and field assignments, and recovered all available field and year counts for both phases. All v2 flags are v1 flags. I used Wilson intervals and Pearson's test on unsummarized outcomes. Percentages follow.

| Field | Flags / papers | Raw % | Wilson 95% | Positive / decided | Weighted % |
|---|---:|---:|---:|---:|---:|
| F00 unclassified | 815 / 411683 | .19797 | .18485–.21202 | 10/20 | .09898 |
| F01 multidisciplinary | 85 / 81546 | .10424 | .08431–.12886 | 14/20 | .07296 |
| F02 oncology | 134 / 39944 | .33547 | .28334–.39715 | 16/19 | .28250 |
| F03 neuroscience | 73 / 53772 | .13576 | .10800–.17064 | 11/20 | .07467 |
| F04 cardiovascular | 64 / 29910 | .21398 | .16762–.27312 | 18/20 | .19258 |
| F05 microbiology | 80 / 48985 | .16332 | .13125–.20319 | 12/20 | .09799 |
| F06 molecular | 159 / 63693 | .24964 | .21377–.29150 | 17/20 | .21219 |
| F07 chemistry | 73 / 58793 | .12416 | .09877–.15607 | 15/20 | .09312 |
| F08 ecology | 58 / 45423 | .12769 | .09880–.16501 | 14/20 | .08938 |
| F09 public health | 57 / 37799 | .15080 | .11642–.19531 | 8/20 | .06032 |
| F10 clinical | 375 / 126712 | .29595 | .26751–.32740 | 15/20 | .22196 |

Excluding F00 as appropriate for the ten-field test gives χ²(9) = 190.897905, p = 2.67085 × 10⁻³⁶ and 23/45 disjoint CI pairs using unrounded limits. The original P150 yielded 3,142 Q2 flags. Independence-based inference does not account for shared journals, sources or templates.

I confirmed 150 positives, 40 standard, 16 attributed, 7 self/group, 5 other legitimate, 1 same work, 1 unsure and no recorded failures. The sample fraction is 150/219 = 68.493% (conventional Wilson 62.067–74.282%). Equal draws per stratum strongly underrepresent F00, which contributes 41.3% of flags. The pooled product, 0.13537%, gives the wrong population weights.

For the selected-pair estimand, sum each field's flag count times its decided positive fraction and divide by all papers. This gives 63.869% positive among flags and 0.126234% among papers assuming ignorability of the unsure decision. A rough conditional 95% interval is 0.1062–0.1462%, holding the flag counts fixed. I used the stratified sampling variance summed over fields, K²(1−m/K)p(1−p)/(m−1), divided by total papers squared, with K flags and m decisions. This omits paper sampling, model error and clustering. Provide joint uncertainty and sensitivity to unsure labels. The pooled interval is inappropriate for this estimator.

A random flagged paper contributes its highest-coverage pair. This estimates performance for that selection policy. It can favor conspicuous copying or dominant templates. A negative top pair can conceal another positive, and a positive top pair can be wrong. Report multiplicities, break ties deterministically and adjudicate all eligible pairs for sampled papers to estimate an any-pair outcome.

## (c) Pair referee

I checked prompt-to-verdict linkage, screened the nonpositive reasons and read 25 complete case presentations with verdicts. My positive subset was a Python random sample with seed 403 from the 150 model positives. I selected the other 12 to stress different failure modes. I saw the labels. This is a second AI assessment with selection and anchoring limitations.

* I would retain rows 41, 60, 95, 132, 141, 200 and 206 as substantive reuse candidates given the detector evidence. Row 206 is especially persuasive on matching prose. Row 95 warrants a citation check. Several other judgments rely heavily on the detector because the relevant source section is missing.
* I would withhold a positive decision on rows 13, 105, 148 and 181 because the displayed source does not substantiate the asserted narrative matches. Rows 56 and 154 look dominated by templated reporting or protocol language. Thus I endorse 7/13 model positives as leads, with four unresolved. This is distinct from confirming 150 uncredited words.
* I agree with excluding rows 8, 20, 173 and 217 for formulaic or shared material, 47 and 111 for attribution, 59 for bibliography, 194 for probable self-reuse and 195 for republication. Row 122 is also a clear exclusion given duplication during parsing. I would leave 74 unresolved because a surname with differing initials is weak group evidence. Row 3 remains unsure. Inferring authorship from linguistic style is speculative.

My descriptive positive fraction is 7/19 decided (36.8%, or 7/25 if all uncertainties are counted against confirmation). It is deliberately enriched for problematic cases and cannot replace the study estimate. There is no human reference standard here.

The model is disclosed in both documents and identifiable in code. Calling the process blind requires qualification. Metadata columns are withheld but text reveals journals, affiliations and countries. The prompt leads with detection, direction and citation judgments. In `referee_pairs.py` lines 67–96 and `referee_q2.py`, Q shows up to three longest **v1** spans with 40 tokens per side, capped at 900 per excerpt, including gaps, methods and discarded text. R shows a single window from 40 tokens before the first hit to 300 after, without a section label. This differs from the frozen 200-word context and both labels. Lists stop at 25 normalized names. Q loses numerical citations, punctuation and quotation evidence.

In 41/150 positive prompts I found no shared contiguous eight-token sequence between any marked Q segment and the displayed R window using lowercase ASCII runs of length ≥2. This is a display diagnostic. Matches can exist elsewhere in R. For example row 181 presents tabular source material while the verdict asserts a discussion match. A model cannot reliably adjudicate absent evidence. Use paired aligned original passages, intact references and quotations, full contributor checks, blinded independent human reviewers and adjudication on a probability sample. Report disagreement and uncertainty. A model is useful for triage here.

## (d) Implementation audit

**A6(ii) is the central defect.** NOTES requires positive coverage by matched sampled fingerprints of df ≤5. In `rescore_v2.py` lines 34–53, `tokm` marks every matched eight-shingle, then `common` subtracts positions touched by a sampled match above five. Tokens with no sampled match survive. Tokens touched by both rare and common sampled shingles are vetoed even though the amendment refers to removing those supported only by common ones. The negative mask follows the spirit of A1, which creates some ambiguity, but fails the explicit positive requirement and REPORT's claim that only near-unique text counts.

* In `check.py` an identical 600-token synthetic passage with 71 sampled fingerprints, all assigned df 6, still scored 207. All 71 satisfy the original candidate rarity cutoff.
* In `validate.py` I reconstructed Q and directly compared token tuples to each public R text, using the package hash only for the sampling decision. I counted the union of eligible Q positions under **any** shared sampled shingle, ignoring df and waiving the run minimum. Of 220, 207 reported scores exceed even that ceiling and 164 ceilings are below 150, including 117 positives. Row 206 scores 174 against a ceiling of 86.
* In `all.py` I independently used the package hashes, full-match run boundaries and ≥12 retained positions per run before counting non-methods tokens. Even allowing every sampled hit, 176/220 fell short, including 125 positives. These are necessary-condition checks on the sampled pairs, independent of the unavailable df counts. They do not determine a new paper rate.

Specify mixed-support handling. If rare support wins, the v1 ≥150 prefilter and A2 pruning need reconsideration because removing a veto can increase coverage. Revisit all relevant candidates. Preserve the current result as a separately named exploratory screen.

Other findings follow.

* A0, the 1/8 hash rule, distinct four-fingerprint candidate test, same-PMCID removal, A1 negative mask and A2 reachability for v1 agree broadly. `rcache.py` deduplicates within each R document. `index_r.py` sums over all available R shards for each Q chunk. Chunking changes the lookup set, not df for a given fingerprint. There is no check that every expected shard exists. `fetch_r.py` skips 403/404 records and can write DONE despite discarded error shards.
* Alignment unions Q positions matching anywhere in R, including repeated use of one R passage and separated or reordered fragments. Gaps ≤10 connect runs without contributing unmatched tokens. The minimum combines methods and non-methods. These are normalized token counts, not a continuous verbatim passage. ASCII splitting and number deletion amplify some forms and suppress other languages.
* `prep_q.py` visits every descendant paragraph and also flattens child text within each parent. In row 122, counting nested paragraphs once reduced even unrestricted shared non-methods positions from 164 to 82 (`nest.py`). Seventy-nine reviewed Q XMLs contained nested body paragraphs, though this alone does not imply inflated scores in all 79. Abstract paragraphs bypass section flags. Protocols under other titles, some captions, nonstandard quotes and body bibliographies survive. Filters can also remove legitimate narrative. A6(i) and (iii) broadly match, but title substring matching catches unrelated words, and only R must have an author. Six reviewed Q records had none parsed.
* All 220 re-fetched pairs reproduced the code's earlier, UN, different-work classification. Earliest JATS publication month is compared strictly. Unknown dates drop out and tied months are ambiguous. Missing or nonnumeric months silently become December, potentially reversing order. Latest-version text may postdate the nominal publication. No causal direction follows. AU150 and DUP count both directions, unlike UN and CI. Clarify this relative to FREEZE §4.
* Shared identifiers, normalized equal titles, notice types and related-link substring matches exclude many duplicates but can suppress unrelated works. Preprints, translations and versions with differing titles and no link can escape. Surname plus initial collisions suppress UN, especially for large teams and common names. Reversed names, transliteration, absent surnames, group contributors and ORCIDs discarded without a parsed surname can inflate it. Seven group labels are suspicions, not seven verified identity errors.
* Citation matching is bidirectional but limited to selected back-matter tags and DOI links. Plain references, body links, variant identifiers and numeric `pmc` values with inconsistent prefix handling can escape. Scanning all back matter also admits incidental links. Row 111 shows reverse attribution despite the negative flag. Replace categorical claims about authors, exclusions and citation absence with operational wording.

## (e) Controls and the proposed lower bound

C1 correctly reports 147/150 (98%) passing 95% and 118/150 (78.67%) failing 80%. The joint control failed under the frozen rule. Label the arm failed as required and the analysis exploratory. A3 assesses retrieval and alignment of at least half the normalized tokens in a 150-whitespace-word implant. The numerator can include matches elsewhere in the host. It does not require a 150-token flag, XML filtering, authorship, citation or direction. Synthetic records lack metadata, are filtered from classification and never receive the promised v2 C1 assessment.

C2's recorded positive-control yield is 113/596 (18.96%) for P150 or CI150, 73/596 (12.25%) for P150 and 111/492 (22.56%) for AU150 or DUP. The reported 68/596 (11.41%) v2 is printed by rescore code but absent from the saved C2 result. The private non-Q outcomes lack reason labels. Their 1,084 rows versus 1,088 control memberships are consistent with four pilot overlaps under the code's deduplication. Publish the flow and v2 aggregate. Drop missing DOIs before string conversion and prevent duplication labels overwriting plagiarism at the paper level. These sets require usable XML and include article-level reasons. A hit anywhere need not recover the retracted passage. Missing sources are plausible but the reasons for misses were not measured.

Poor sensitivity alone cannot order measured and true prevalence. False positives may exceed false negatives. Even the weighted estimate depends on imperfect model specificity. Shared guidelines, licensed or translated reprints, templates including case reports, shared third sources, missed attribution and duplicate extraction can all inflate it. Permission and credit are separate questions. A verified subset of true instances could support a conservative estimate with sampling uncertainty. The present data support an estimate of screen yield only.

## (f) Fields

The four selected fields have 732/260,259 versus 426/326,318 in the six other classified fields. That is 0.28126% versus 0.13055% (2.15×), weighted 0.22548% versus 0.08145% (2.77×). The reported 0.84 and 0.62 are compatible with 66/79 and 74/120 judgments. Flag-weighted precisions are 0.802 and 0.624. Including F00 in the remainder gives 1,241/738,001 or 0.16816% and 0.09123% weighted, ratios 1.67 and 2.47. “The rest” needs an explicit exclusion. F00 includes journals with no matching rule as well as unmatched journal names.

The four are the highest classified raw rates, selected after inspection. Keep this descriptive. My grouped binomial check adding field to categorical year reduces deviance by 192.25 on 9 df. Removing the ten journals with most flags separately in each group leaves 0.227% versus 0.117%, an exploratory stress test. Neither excludes journal composition, article type, language, unequal field coverage or different error rates. Report journal concentration and cluster-aware sensitivity, the promised reference coverage and field-specific validation. Journal-level first-match MeSH assignment is a proxy for article discipline.

## (g) Time

Withholding a behavioral decline claim is correct. The main series is nonmonotonic. In `agg_q2.py`, eligible earlier v2 pairs trigger (b) for source year ≤2015 inclusive and (c) for source YYYYMM ≤ query YYYYMM minus 200, a valid two-year month comparison for valid months. Sets deduplicate queries and all usable queries stay in the denominator. This implements P2.4 for the redefined primary as coded. Dates for the comparison come from JATS while table years come from the sampling file. The public counts total 507 and 1,015 respectively. The private outcomes lack both flags and source dates, so only the unrestricted series can be independently reconstructed paper by paper.

The fixed cutoff increasingly excludes recent sources. A two-year gap still leaves changing source supply. Publication lags, partial 2026 deposits, later revisions, article mix and date imputation complicate both. Show every year, distinguish the inclusive cutoff from “pre-2015,” and avoid implying a trend test or three independent confirmations.

## (h) Countries and institutions

The Q2 file is sorted by country/territory code, with 120 rows, minimum n = 103, counts and Wilson intervals. Its caveats and placement are appropriate for a descriptive appendix. Include unknown share and scope in an accompanying data dictionary for standalone use. First-affiliation assignment may fall back to the first available affiliation. Last-token lookup after digit removal risks interpreting state abbreviations as countries. Validate this before geographic interpretation. There is no country-specific precision calibration.

The P2.2 gate was honored for institutions. Coverage is 3,258/3,699 = 88.08% and agreement 2,771/3,258 = 85.05%, below 90%. The matcher has an unregistered 20-word cap and requires text and a recognized embedded ID for validation. Name-based country fallback was also abandoned, a prudent extension of a gate worded for institutions. The claimed predominance of particular error types needs a coded breakdown. The withheld working table confirms 314 qualifying institutions, 276 with zero flags, 29 with one, eight with two and one with three. Withholding is sensible despite the planned release. The scripts still generate both institution files in the public results directory. Move them to private output by default.

## (i) Numerical reconciliation

I read all result files, checked count-derived rates and intervals across the CSV tables using the code's z = 1.96, and compared the manuscript rows to the saved outputs and independent calculations. The following discrepancies and evidentiary gaps qualify the matches above.

* REPORT §3's 0.19–0.24% through 2024 omits 2017 at 0.266% and 2018 at 0.247%. The range rounds to 0.19–0.27%. Every displayed year row agrees with the table.
* REPORT §6's identical ordering is false. The pilot v2 top two and next two switch order in Q2, and ecology moves from last. The same four lead both. The pilot counts 129 and 85 over 49,954 and p = 0.0005316 and 0.002207 check out. The pilot v2 text file reports three disjoint pairs versus four using full precision. Rounding masks one. This does not change the decision.
* The pooled product rounds to 0.135%, versus 0.136% after multiplying the rounded raw rate. The reciprocal range from exact inputs is 681–815, about 680–820 to tens, rather than 680–810. Both documents attach this pooled sensitivity range to a different main estimator. The 0.126% and approximate 1 in 790 or 800 agree with field weighting. The ALL row in `q2_precision.csv` gives only the pooled product.
* For the six-field comparison REPORT gives 0.082% versus 0.08145% (0.081% at three places). Neuroscience gives 0.07467% (0.07% at two places) versus 0.08% after intermediate rounding. At three places the saved oncology and neuroscience products are 0.282 and 0.075 versus 0.283 and 0.075 using full inputs. The README's coarser group rates agree for the classified comparison. Use unrounded inputs throughout. All raw field rows, sample sizes, confidence limits, referee counts and displayed precision fractions agree to stated precision.
* “11–12%” spans two definitions. Specify 11.4% v2 and 12.2% v1 to one decimal. The 68 numerator lacks the saved corroboration described above. The single NOMETA record is consistent with an upper count of 1,974. Its ratio to the flag count is 0.0507%, not membership among flags.
* The country table covers 760,811 papers. The remaining 23.786% include small suppressed groups. Neither 23.5% unknown nor 7.8% embedded ROR is independently recoverable from supplied Q2 metadata. Provide counts. The pilot shares are different and cannot validate Q2. Likewise the inventory size 9,429,643 is stated, while actual successful indexing, latest-version completeness, resource estimates, engineering equivalence tests and exact random draw from the universe lack manifests or logs. The 20 × 50,000 design is consistent. Distinguish full inventory from all of PMC.
* Both documents overstate what was excluded, what the referee saw, the random pair design, and the scope of registration. The 998,260 records are usable survivors of the million-record draw. No OA-only or research-article restriction appears in `sample_q2.py`. Both documents refer to a missing `referee/` directory. “Full reproduction” is unsupported.

## (j) Release and reproduction

I found no exposed credentials, machine-specific absolute home paths, individual verdicts, flagged lists, private excerpts or study-author contact lists in the public bundle. There are project-relative references, public credits, handles, a copyright name and a personal ORCID in FREEZE. Confirm intended publication of identifying credits. The role term said to be removed from NOTES still appears in PRIOR_ART. Public bibliographic references are appropriate.

The samples identify individual publications by design. The pilot also contains DOIs and release dates. Releasing unlabelled probability-sample IDs is reasonable for reproducibility, with an explicit statement that inclusion conveys no allegation. Minimize columns, remove redundant identifiers, assess linkage across small cells and document the exception to FREEZE §6's literal prohibition. Replace the blanket promise of no individual papers with a precise promise about no individual findings. Keep the clone, private material and audit directory out of the release.

**LICENSE contains an unrelated maritime data inventory.** Replace it. CC BY 4.0 can cover original contributions. [PMC Article Datasets](https://pmc.ncbi.nlm.nih.gov/tools/textmining/) distinguishes the OA subset, manuscripts and other collections, with article-specific permissions. AWS is an appropriate retrieval route. Document applicable terms, including any processing by an external model, and avoid relicensing source text. [Crossref's metadata terms](https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-metadata-license-information/) list Retraction Watch as CC0, as does [ROR for registry data](https://ror.org/about/). Cite exact snapshots. I found no public redistribution of article full text or raw control databases.

`run_all.sh` is an outline. It lacks an inventory builder or `latest.txt`, journal map construction, consistent PF_DIR paths (controls versus sampling), initialization of `private/` and `data/rfp/`, and a supplied clean-room wrapper. Q2 readers expect an uncompressed CSV while the bundled file is gzipped. Regeneration requires missing upstream inputs. The pilot pass can return success by touching a failure marker. The v2 pilot field text and weighted overall and cluster calculations lack executable production steps. Add a tested clean-start workflow, pinned manifests and checksums, fail-closed coverage checks, adequate disk accounting beyond compressed R and a small fixture. Retain aggregate-only release checks.

## (k) Prior work

I searched the web, PubMed/PMC-indexed literature and an academic search index for PMC full-text plagiarism, text reuse by discipline, prevalence, detector evaluation and recent large-scale studies. I found no exact precedent for the narrowly specified combination. This limited English-language search cannot establish priority.

[Sun et al.](https://pubmed.ncbi.nlm.nih.gov/20856807/) studied 72,011 PMC texts. [Citron and Ginsparg](https://arxiv.org/abs/1412.2716) studied arXiv through 2012. [Webis-STEREO-21](https://pubmed.ncbi.nlm.nih.gov/36702840/) covers disciplines and reuse without deciding legitimacy. Add [Gipp and colleagues' PMC detection evaluation](https://www.gipp.com/wp-content/papercite-data/pdf/gipp13b.pdf) and the [Scientometrics systematic review of software-assisted prevalence studies](https://doi.org/10.1007/s11192-021-04140-5). The manuscript's qualified “did not find” is reasonable. It should not imply that this study has established real-world precision and recall for the final outcome. Mark PRIOR_ART's prospective claims about institutions, coverage and paraphrase as historical plans.

## Required fixes

1. **FATAL** — Resolve A6(ii), correct nested extraction, rerun candidate scoring and all dependent analyses and controls, and separately report the current implementation. Freeze any new choices before recomputation.
2. **FATAL** — Withdraw the prevalence lower bound and categorical claims about copying, attribution and all PMC OA papers. Define the sampling population and measured screen outcome accurately. Treat C1 as failed and supply the missing v2 evaluation.
3. **FATAL** — Rebuild aligned evidence and validate the paper-level endpoint independently before claiming calibrated prevalence. Use design weights and joint uncertainty. If human validation is unavailable, confine conclusions to algorithmic flags and exploratory model judgments.
4. **FATAL** — Correct the release licence, public identifier promises and reproduction claims. Prevent accidental publication of private or withheld outputs.
5. **NON-FATAL** — Correct the numerical and chronology qualifications above, supply missing aggregate denominators and control provenance, reconcile omitted analyses, and distinguish model triage from peer review.
6. **NON-FATAL** — Keep the field contrast descriptive, include F00 sensitivity and coverage and journal checks, validate geography, retain the time and institution cautions and update related work.

VERDICT: REVISE
