# Computational validation

## Integrated validation

The complete original-SAV-to-publication pipeline was executed on an authorised macOS arm64 machine on 11 December 2026 using [commit 2e6d16f6cebc5838cf993314559ce622cf09a94d](https://github.com/bnetoketim/Childhood_Trauma_Nigeria/commit/2e6d16f6cebc5838cf993314559ce622cf09a94d), Python 3.13.7, R 4.6.1, foreign 0.8-91 and logistf 1.26.1. The following results are based on the recorded local execution transcript and validation reports retained in authorised storage.

| Component | Acceptance result |
| --- | --- |
| Original SPSS import | 168 records; 84 per clinical group |
| Reconstructed analytical dataset | 168 × 47; exact values and missingness; identical row order |
| Fresh Python profile comparisons | 145/145 |
| Independent R profile comparisons | 145/145; zero recorded warnings |
| Publication table assertions | 290/290 |
| Display CSVs | 22/22 byte-identical |
| Word collections | Four regenerated |
| Fresh plotting CSVs | 13/13 comparisons passed |
| Figure rendering | Nine candidates generated |
| Figure fingerprints | Nine sets verified in each compared run |
| Candidate PNG comparison | Nine exact decoded RGB matches to reviewed candidates |

The original SAV fingerprint, analytical-input lineage, checkout and dependency checks passed. Reference inputs were used for verification, not as substitutes for newly calculated estimates. No individually paired models were fitted.

## Independent statistical validation

| Comparison family | Passed | Recorded warnings |
| --- | ---: | ---: |
| Separate psychiatric case-status domains | 5/5 | 0 |
| Circumstances: any-domain outcome | 18/18 | 0 |
| Circumstances: exploratory domain outcomes | 90/90 | 0 |
| Mutually adjusted psychiatric case-status domains | 5/5 | 0 |
| Four-domain psychiatric case-status sensitivity | 2/2 | 0 |
| Four-domain circumstance sensitivity | 18/18 | 0 |
| Final psychiatric case-status contrasts | 7/7 | 0 |
| Total | 145/145 | 0 |

The count includes repeated coefficient contrasts rather than 145 distinct models. Comparison criteria are described in [statistical validation](../statistical_analysis/statistical_validation.md); targeted execution is documented in [profile refitting](profile-refitting.md). The earlier reference-based R and table checks also passed on the authorised machine.

## Figure validation

All nine figures were rendered and their input and script fingerprints verified. Four candidates matched approved PNG artwork exactly; five were reviewed for scientific content and accepted with minor raster/layout differences. Numerical checks covered 24 proportions and Wilson intervals, three adjusted odds ratios and intervals, 18 pooled contrasts, and 96 clinic-stratified cells. In the integrated run all nine fresh candidates matched the reviewed candidates exactly. See [figure register](figure-register.md).

## Source integrity and scope

The [source manifest](../code_manifest.csv) records 26 archived sources and their distributed-source fingerprints. Editorial revisions after the integrated test removed obsolete comments and Word table notes without editing numerical formulas or CSV formatting; the original hashes and tested commit are retained. Static integrity checks verify the distributed files. The editorial revisions do not constitute a new integrated execution.

The evidence establishes computational reproducibility on the tested authorised environment, not independent external replication or reproducibility on arbitrary operating systems. Full-resolution PDF/TIFF and binary Word equivalence were not tested. Statistical agreement does not establish absence of scientific bias. The repository distributes code and documentation, not participant data or the restricted comparison packages.
