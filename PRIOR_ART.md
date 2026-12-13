# Prior art (checked 2026-12-11, before any data analysis)

The question is whether copied text in published papers clusters by field, country, institution and year. The idea
comes from TMT (@TMTLongShort) on a podcast: scour every paper for plagiarism and look for systemic patterns by
department and discipline. Blacklight (@BlacklightSci) showed the RNG version of this kind of corpus scan.

## What exists

| Work | Corpus | What it measures | Open? | Gap for this question |
|---|---|---|---|---|
| Citron & Ginsparg, PNAS 2015 ([arXiv:1412.2716](https://arxiv.org/abs/1412.2716)) | arXiv 1991-2012 full text | Winnowed 7-gram overlap. Pairs are split into common author (AU), cited (CI) and neither (UN). Countries come from the submitter's email domain. | Paper only. arXiv's per-paper overlap flags are not public. | Only arXiv (physics, math, CS). Ends in 2012. No biomedical fields, institutions or departments. |
| Sun et al., PLoS ONE 2010 ([PMC2939881](https://pmc.ncbi.nlm.nih.gov/articles/PMC2939881/)) | 72,011 PMC full texts | eTBLAST similarity by section, with same-author and different-author pairs split | Data "on eTBLAST.org" (no licence stated) | No field, country, institution or year breakdown. Tiny by today's PMC (9.4M). |
| Déjà vu (Errami, Garner et al. 2007-2009) | MEDLINE abstracts | Highly similar abstract pairs: 0.04% with no shared author, 1.35% with a shared author | Database offline | Abstracts only. |
| Webis-STEREO-21 (Gienapp et al., [Sci Data 2023](https://www.nature.com/articles/s41597-022-01908-z), [arXiv:2112.11800](https://arxiv.org/abs/2112.11800)) | 4.27M CORE open-access papers, 1860-2018 | 91.5M reuse cases (MinHash source retrieval plus alignment). Precision 0.93, recall 0.46 on PAN-13. Has a field of study and year per paper. | Yes, [Zenodo](https://doi.org/10.5281/zenodo.5575285) | The authors say it is "not a collection of plagiarism cases": no author-overlap split, no citation split, and boilerplate is kept (most cases are in the last 5% of papers). No country or institution. Ends in 2018. Reports case counts per discipline, not per-paper rates. |
| Problematic Paper Screener (Cabanac, Labbé, Magazinov; [site](https://dbrech.irit.fr/pls/apex/f?p=9999)) | Dimensions-indexed literature | Tortured phrases, SCIgen and Mathgen, citations to retracted papers, and others | Web flags. No bulk download or licence found. | Fingerprint detectors, not text overlap between papers. No rates by field with denominators. |
| Crossref Similarity Check / iThenticate | Publisher submissions | Overlap against Turnitin's closed corpus | Closed | Results are not published. |
| Retraction Watch database ([Crossref GitLab](https://gitlab.com/crossref/retraction-watch-data)) | All retractions | Retraction reasons, including plagiarism of text or article, and duplication | Open (daily CSV) | Counts retractions, not undetected copying, and depends on who gets investigated. |
| PlagBench (NAACL 2025), PAN 2025 generative plagiarism task, Wahle et al. 2022 | Benchmarks | LLM paraphrase plagiarism detection | Open benchmarks | No corpus prevalence. |
| Abalkina 2024 (hijacked journals), country-and-discipline dissertation studies | Narrow samples | Plagiarism prevalence in selected venues | Varies | Not corpus-wide. |

| Paper-mill text classifier (BMJ, Jan 2026; [QUT summary](https://www.qut.edu.au/research/article?id=203171)) | 2.65M PubMed cancer papers, 1999-2024 | A BERT classifier trained on 2,202 retracted paper-mill papers flags 9.87% as textually similar to them | Unknown | Stylistic similarity to mill papers, not copied text between papers. Cancer only. Titles and abstracts. |

Re-checked 2026-12-11 for 2025-26 at-scale PMC plagiarism studies (three more searches), at the coordinator's request,
before any compute. None found with by-field or by-institution text-overlap rates on PMC.

Search limits: two web searches per topic. I did not search Scopus, WoS or Chinese-language literature. "Not found" here
does not mean it does not exist.

Added 2026-12-12 after study-referee round 1: Gipp et al. 2013, citation-based plagiarism detection evaluated on
PMC ([PDF](https://www.gipp.com/wp-content/papercite-data/pdf/gipp13b.pdf)), and the systematic review of
software-assisted plagiarism prevalence studies in Scientometrics (2021,
[doi:10.1007/s11192-021-04140-5](https://doi.org/10.1007/s11192-021-04140-5)).

## What this lane adds (written 2026-12-11, before the data: these are plans; REPORT.md says what was delivered)

1. Per-paper rates with denominators for 10 biomedical and adjacent fields. The query set is 50,000 PMC OA papers
   from 2016-2026, searched against the full PMC article dataset (9.43M articles). The rates come with Wilson CIs and
   a year-adjusted model.
2. A plagiarism-grade definition rather than raw reuse. Pairs are split into common-author, cited and neither,
   following Citron & Ginsparg. Boilerplate, quotations, back matter, other versions of the same work, and correction
   or retraction notices are excluded. Methods-section reuse is reported separately.
3. Rates by country and institution, where institution comes from the ROR IDs PMC already carries in affiliations.
   Department strings are parsed where present. Countries and institutions are only reported above a minimum n.
4. Measured detector quality, which none of the above report for a prevalence study:
   - recall on planted copies;
   - recall on Retraction Watch plagiarism retractions present in PMC;
   - precision from a blind referee on a random sample of flagged pairs.
5. A secondary paraphrase arm using sentence embeddings, with planted LLM paraphrases as its recall control.
6. 2019-2026 coverage, the LLM era, which none of the full-text studies above reach.

The limitation that stays: the reference corpus is PMC only. Copying from sources outside PMC is missed. Fields whose
sources sit outside PMC (engineering, chemistry) will be undercounted most. The study reports, per field, the
share of each paper's references that are in PMC as a coverage indicator.
