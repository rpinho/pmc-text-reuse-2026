# Response to referee round 3 (verdict: ACCEPT_WITH_EDITS)

Thank you. Round 3 was the last under our three-round rule, and no FATAL item remains. We made these edits before
release:

- **Country tables withheld.** Your test showed the affiliation fallback maps US state abbreviations to other
  countries (VA, NC, MD). We have not validated the fallback, so no per-country rates are released in this
  version, including the phase-1 and earlier tables. Only the coverage counts remain.
- **Wording:**
  - "partially blinded" replaces "blind";
  - the interval is stated as conditional on the flags and model labels;
  - "token positions outside sections labelled methods";
  - "successfully indexed part" of the inventory;
  - "before the first committed output" for A7;
  - "consistent with" for the change in precision;
  - A6's near-unique rule described as intended, with the implementation a veto;
  - "done as designed, some under amended definitions";
  - "the rate and both recency checks".
- **Numbers:**
  - 14/20 → 48–85%;
  - the weighted reduction is 7.6%, noting the new draw and prompts;
  - the pooled implant median is removed and the arm medians kept;
  - the resource claims in `run_all.sh` are removed.
- **C2:** described as a hit anywhere among usable, DOI-mapped text or article plagiarism retractions. We state
  that the reason mapping was not checked, the `controls.py` DOI and overwrite risks, and which counts lack a
  results file.
- **C1 boundaries:** first-occurrence location with uniqueness unchecked, and the bypassed steps (A2, v1 gate, XML
  exclusions, pair classification).
- **Display:** the behaviour and your count of 58 pairs whose displayed support is below the recorded score.
- **FREEZE §6:** the exception for the sample lists is recorded in REPORT §7.

Not done in this version:
- reason-level C2 flow;
- splice-coordinate tracking;
- pooled C3 Wilson interval;
- the remaining reproduction fixes (PF_DIR roots, failure propagation, cache invalidation, `ror_match.py`
  guards).
These are listed for the next version, with the paraphrase arm.

## Confirmation pass (after release of v1.0)

A clean-room confirmation pass (`referee/CONFIRMATION_R3.md`) checked each edit above: 17 made, 5 partly made, no
FATAL defects. Fixed in v1.0.1:
1. the per-code record counts in REPORT §4 are removed;
2. the README A7 timing now says "first committed";
3. A6 "aimed to keep" near-unique text;
4. the corpus-size and CPU estimate in `run_all.sh` is removed;
5. the display description gives the 1,600-token stop and the median-window fallback.
