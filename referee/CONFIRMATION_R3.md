# Round 3 confirmation

I checked the edits claimed in `referee/RESPONSE_R3.md` against the local release. The two copies of the round-3 report match byte for byte. I excluded the work explicitly deferred in the response. Line references below use R for `README.md` and P for `REPORT.md`.

| Claimed edit | Status | Evidence |
|---|---|---|
| Withhold country rate tables, including earlier versions | MADE | R69 “Country tables are withheld” and P108 “The phase-1 and earlier country tables use the same fallback and are withheld too.” No rate table in any of the 23 results files. See defect 1 for the separate prose check. |
| Partial blinding | MADE | R9, R21 and P15 “a partially blinded AI model” |
| Conditional interval | MADE | R10 and P17 “conditional on the flags and model labels” |
| Measurement definition | MADE | R6–7 and P12 “normalized token positions outside sections labelled methods” |
| Search scope | MADE | R15 “the successfully indexed part of the 9.43M records listed” and P123–124 “we can't certify that every listed record was searched.” |
| A7 chronology | PARTLY | P251 “before the first committed phase-2 P150v3 output” but R44 “before any phase-2 output under it” |
| Interpretation of precision change | MADE | P258 “It is consistent with A7 removing weak matches” and P264 “We can't separate these effects, or the new draw.” |
| A6 intention and veto | PARTLY | P243–244 “kept only near-unique text (as intended; the implementation was a veto)” conflicts with P247 “a passage with no near-unique support still counted” |
| Protocol accounting | MADE | P271 “Done as designed (some under amended definitions, as listed next)” |
| Recency wording | MADE | R28 “the rate and both pre-registered recency checks are lower in recent years.” P90 “All three series are lower in recent years.” |
| Neuroscience and psychology interval | MADE | P59 “14/20 (48–85%)” |
| Weighted reduction and changed judgments | MADE | P41–42 “the weighted estimate by 7.6% (0.126% to 0.117%). The weighted change also reflects a new referee draw and new prompts” |
| Remove pooled implant median, retain arm medians | MADE | P211 “a median of 139 tokens in the verbatim arm and 138 in the edited arm.” Both match `results/c1_planted_v3b.json`. |
| Remove resource claims | PARTLY | `run_all.sh` line 4 “Needs the ~135 GB corpus plus caches and indexes (total not measured) and many CPU-hours.” |
| C2 population, hit definition and unchecked mapping | MADE | R53–54 and P28–29 “usable, DOI-mapped records retracted for text or article plagiarism” and “the reason mapping was not checked”. P227 “A hit anywhere in the record counts.” |
| C2 DOI and overwrite risks | MADE | P231–232 “missing DOIs can match each other and a duplication row can overwrite a plagiarism label for the same paper” |
| C2 support for counts | MADE | P232–233 “The 68 and 62 counts have no reason-level results file” and “only 73, 113 and 111 are in `results/c2_retraction_watch.json`.” Confirmed for the five counts discussed. |
| C1 location and uniqueness | MADE | P219–220 “the first exact occurrence of its token sequence after deduplication” and “we did not check that each occurrence is unique.” |
| C1 bypassed steps | MADE | P220–221 “C1 bypasses A2, the v1 gate, XML exclusions and pair classification.” |
| Display behaviour | PARTLY | P187–188 “Within a paragraph the display keeps the original characters; across paragraphs it collapses to tokens. Runs are shown longest first” but P181 still says “each counted run's query text”. |
| Display shortfall count | MADE | P194 “in 58 pairs (50 judged positive), the displayed support is below the recorded score.” Matches the round-3 report §(e). |
| FREEZE §6 exception in §7 | MADE | P303 “the released sample lists identify papers. They carry no outcomes.” |

## Independent checks

- **Geography.** The only country statistics in `results/` are aggregate coverage measures in `tests.json` and `q2v3_country_summary.json`. Neither document reports per-country rates. README gives a coding example only. REPORT also gives individual code counts.
- **Wilson interval.** The F03 row of `results/q2v3_precision.csv` gives 14 positives among 20 decisions. The two-sided 95% Wilson limits are 48.1027% and 85.4523%, rounding directly to **48–85%**. The CSV upper limit of 0.855 is already rounded.
- **Weighted reduction.** For each version I joined the field and precision CSVs by field, summed flags × positives / decisions across the 11 fields and divided by 998,260. I used `refereed` for v2 and `decided` for v3, excluding the pooled v2 ALL row. The rates were 0.12623386% and 0.11668118%. The relative reduction was 7.56744%, or **7.6%**.
- **Consistency.** The A7 timing statements differ in scope. I found no other new conflict between README and REPORT in the round-3 edits.
- **Integrity.** Running `shasum -a 256 -c SHA256SUMS` inside `data/` returned “q_sample.csv: OK” and “q2_sample.csv.gz: OK”. The manifest covers both data files.

## Defects

1. **NON-FATAL** — P103–105 names the Holy See, New Caledonia and Moldova, then says “Those three codes hold 353, 859 and 1,373 records”. These are per-code counts, not rates. They fail the broader check for no per-country claims. Remove the three counts while retaining the fallback examples and aggregate coverage.
2. **NON-FATAL** — R44 asserts that A7 preceded any output. P251–252 explicitly says the history “can't show when outputs were first generated”. Qualify the README claim with “first committed” as in REPORT.
3. **NON-FATAL** — P243–244 still presents the intended A6 restriction as achieved despite the added parenthesis. Change “kept only” to “aimed to keep only” to agree with P247 and R42.
4. **NON-FATAL** — The old total storage, runtime and core estimates are gone, but `run_all.sh` line 4 still estimates corpus size and CPU demand. The response overstates the extent of removal.
5. **NON-FATAL** — P181 implies every run is shown. `code/referee_q2_v3.py` lines 71 and 83–93 stop adding runs once the running query length reaches 1,600 tokens and can replace a dispersed source span with a window around the median hit. Qualify “each” and mention both limits.

CONFIRMATION: DEFECTS_FOUND
