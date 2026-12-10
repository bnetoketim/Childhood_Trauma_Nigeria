# Computational validation record

## Statistical validation

Executed independently using R 4.6.1 and logistf 1.26.1 on macOS. The source records are retained in authorised local archives.

| Comparison family | Checks | Passed | Recorded warnings |
| --- | ---: | ---: | ---: |
| Domain-specific psychiatric case models | 5 | 5 | 0 |
| Circumstances: any-domain outcome | 18 | 18 | 0 |
| Circumstances: exploratory domain outcomes | 90 | 90 | 0 |
| Mutually adjusted psychiatric case models | 5 | 5 | 0 |
| Four-domain psychiatric case sensitivity | 2 | 2 | 0 |
| Four-domain circumstances sensitivity | 18 | 18 | 0 |
| Final psychiatric case profile contrasts | 7 | 7 | 0 |
| **Total** | **145** | **145** | **0** |

The count represents coefficient comparisons, including repeated contrasts, not 145 independent fitted models. Numerical agreement covers the quantities tested in each script; absence of warnings does not establish absence of bias.

Source evidence: Okeke_Stage6_Complete_R_Validation.zip (113), Okeke_Stage6_Addendum_R_Validation.zip (25), Okeke_Stage7_R_Validation.zip (7). See scripts/revalidate_local.sh to rerun locally. The original statistical validation is distinct from testing a fresh GitHub checkout.

### Local GitHub-checkout reproduction — 10 December 2026

The repository maintainer cloned the repository, confirmed a clean working tree on main, and passed the 25-source manifest and Python syntax check. The three R validation scripts were then invoked directly from the checkout using private copies of the extracted analytical inputs. The maintainer supplied terminal output showing 113 principal, 25 additional and 7 final coefficient comparisons passed, all within the scripted numerical tolerances, with zero recorded warnings. R 4.6.1 and logistf 1.26.1 were confirmed. These results repeat the existing 145 checks; they do not represent additional independent contrasts. The archived input data and detailed local output are not distributed. This is evidence from the reported local execution, not a rerun from the raw SAV file or an independent external audit.

## Publication-table reproducibility

9 December 2026: the recovered 09_prepare_tables.py was executed in a fresh local workspace with copies of the frozen base, validated reporting and final table-reference archives. All 290 assertions passed, four Word table collections were generated, and all 22 display CSVs matched the frozen references byte for byte. Word file binary identity was not tested (document metadata may differ). The table regeneration depends on previously prepared validated inputs; it does not establish complete raw-to-report automation.

### Local GitHub-checkout table reproduction — 10 December 2026

The maintainer supplied terminal evidence of a successful run of `scripts/rebuild_tables_local.sh` using extracted analytical inputs and a dedicated macOS arm64 Python 3.13.7 virtual environment. All five direct dependencies matched `requirements-table-test.txt`; pip reported no broken requirements. The runner completed all 290 assertions, regenerated four Word table collections, and confirmed byte-for-byte identity of all 22 display CSVs against frozen references. This repeats the prior table-generation test using the GitHub checkout. Word binary equivalence was not tested. The run used frozen intermediate inputs, not a new reconstruction from raw SPSS data. See software-environment.md for the reported installed versions. Full environment export and figure-generation tests remain outstanding.

## Source integrity

The initial 34-file source import was verified by comparing Git blob hashes with the original local package. All 34 matched. The 25 recovered R/Python scripts were independently checked against the SHA-256 provenance manifest; all Python sources passed syntax parsing. R execution was not repeated in the repository setup environment because R was unavailable.

## Outstanding

Three exact final figure-generation sources, a fully consolidated raw-data-to-validated-reporting step, full dependency locking, clean-checkout figure regeneration, testing the revised dual-input R wrapper (the table wrapper passed on macOS) and study-team release approval. No restricted participant data or result tables are included here.
