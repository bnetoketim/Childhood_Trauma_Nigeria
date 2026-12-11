# Childhood trauma and childhood circumstances in southern Nigeria

**Research software and computational reproducibility repository**  
Hospital-based clinical epidemiology study | Two complementary manuscripts from one clinical sample | Private pre-release

This repository preserves the analytical source code and reproducibility documentation for two complementary investigations using the same clinical study sample. The original participant-level data are not distributed.

## Research scope

| Investigation | Analytical focus |
| --- | --- |
| Childhood trauma and psychiatric case status | Age- and sex-adjusted unconditional Firth logistic regression, domain-specific associations, cumulative trauma burden and sensitivity analyses |
| Childhood family and community circumstances | Descriptive contrasts in the pooled clinical sample and age-, sex- and clinic-adjusted Firth regression, including exploratory domain-specific analyses |

The study comprised 168 adults (84 psychiatric cases and 84 screen-negative general outpatients). Groups were matched by age and sex; recorded IDs were assigned afterwards and are not individual recruitment pairs. The two manuscripts are independent scientific reports, not independent datasets.

## Reproducibility at a glance

| Component | Status |
| --- | --- |
| Original analytical sources | 26 scripts preserved with archive-level provenance and SHA-256 fingerprints |
| Independent statistical validation | 145 coefficient checks passed in the original validation and again from a local GitHub checkout on 10 December 2026; zero recorded warnings, including repeat checks |
| Publication table audit | 290 assertions passed and 22 regenerated display CSVs byte-identical to frozen references, repeated from the local GitHub checkout on 10 December 2026 |
| Final figure source | All nine candidates rendered from the macOS GitHub checkout on 10 December 2026; four matched decoded RGB pixels exactly; five passed scientific-content visual review with non-identical raster/layout details; frozen aggregate inputs verified against reporting tables |
| Raw-data reconstruction | Original SAV reconstructed on macOS on 10 December 2026; all 168 × 47 values and missingness agree exactly, same row order |
| Fresh profile refitting | Local SAV-derived model refitting passed on 10 December 2026: 145/145 Python frozen comparisons and 145/145 independent R comparisons; zero warnings |
| Fresh reporting tables | Local SAV-derived reporting passed: 290/290 assertions, 22/22 byte-identical display CSVs, four Word collections |
| Fresh figure inputs | Local SAV-derived figure generation passed: 13/13 input comparisons, nine figures rendered, four exact decoded PNG matches to approved artwork; all nine candidates match the previously reviewed candidate run exactly in the integrated test |
| Fully automated raw-to-publication workflow | Single-command execution passed on authorised macOS machine on 11 December 2026, at commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`; all nine candidate PNGs exactly match the previously reviewed candidates |
| Data access, licence and permanent archive | Subject to study-team and institutional approval |

See the [validation record](docs/validation-record.md) and [release checklist](docs/release-checklist.md) for the distinction between verified results and pending repository work.

## Getting started

Clone the private repository using your authorised GitHub account:

```bash
git clone https://github.com/bnetoketim/Childhood_Trauma_Nigeria.git
cd Childhood_Trauma_Nigeria
python3 scripts/check_code.py
```

For the validated complete SAV-to-publication workflow, follow the [integrated execution instructions](docs/integrated-pipeline.md). This is the preferred route for an authorised reproducibility run. It requires the restricted original SAV, existing comparison packages and reviewed figure run, and both validated environments. Reference files are used for checks only, not to construct new estimates.

To repeat the earlier independently validated statistical comparisons from frozen inputs, use the original restricted archives or their extracted directories in authorised local storage:

```bash
bash scripts/revalidate_local.sh /path/to/authorised/inputs /path/to/new/private/validation
```

To regenerate and compare the 22 publication display tables from the frozen analytical inputs, first activate the dedicated Python environment described in the [execution guide](docs/execution-guide.md):

```bash
bash scripts/rebuild_tables_local.sh /path/to/authorised/inputs /path/to/new/private/tables
```

These commands require new output directories outside the Git checkout. See the [execution guide](docs/execution-guide.md) for prerequisites, input names, the historical reconstruction route and limitations. The wrappers prefer existing extracted directories to ZIP files.

## Publication figure reproduction

Use a separate figure environment outside the checkout; do not modify the validated table environment.

```bash
python3 -m venv /private/okeke-figure-env
source /private/okeke-figure-env/bin/activate
python -m pip install -r requirements-figures.txt
python scripts/reproduce_figures_local.py --project-root /private/study --output /private/new-figure-run
```

The runner uses authorised extracted or archived figure inputs, saves candidate figures and side-by-side comparisons outside Git, and records source/input/output fingerprints. Consult [figure provenance](docs/figure-register.md) and the execution guide for required directory layout and limitations. The three reconstructed final layouts are explicitly distinguished from recovered archived sources. The five non-identical candidates passed scientific-content visual review; retain the approved manuscript artwork. The read-only local input audit passed on 10 December 2026, verifying all nine fingerprint sets and all five frozen-input numerical comparisons.

## Source-to-input reconstruction

The maintained entry point reads an authorised local original SPSS file, reconstructs the analytical input using the archived pre-model logic, and compares all reconstructed values with the frozen reference. See [raw reconstruction gate](docs/raw-reconstruction.md). It does not fit historical paired models or use the frozen reference to construct values. The actual original SAV gate passed on macOS. All four successive SAV-derived gates have passed locally. The [integrated pipeline](docs/integrated-pipeline.md) now orchestrates these gates and compares the new figure candidates against the previously reviewed local run. The single-command execution passed on 11 December 2026. See the [integrated validation record](docs/validation-record.md#integrated-local-execution--11-december-2026).

## Repository navigation

| Path | Purpose |
| --- | --- |
| [code/profile_validation/](code/profile_validation/) | Profile-likelihood estimates and independent R comparisons |
| [code/additional_models/](code/additional_models/) | Mutually adjusted exploratory models and four-domain sensitivity analyses |
| [code/final_reporting/](code/final_reporting/) | Final profile checks and publication table generation |
| [code/figures/](code/figures/) | Recovered plotting and figure validation scripts |
| [code/historical_base/](code/historical_base/) | Original reconstruction and historical analyses, including superseded models |
| [code_manifest.csv](code_manifest.csv) | Original archive, member path and SHA-256 for every recovered script |
| [scripts/](scripts/) | Local execution and code-integrity checks |
| [docs/](docs/) | Scientific decisions, governance, validation, environment and release documentation |

Historical pair-based estimates and Wald-based alternatives are retained for provenance only, not as final or sensitivity analyses of artificial pairs. See [analysis decisions](docs/analysis-decisions.md).

## Data availability and ethics

The code-only repository does not include participant-level clinical information, individual CTQ scores, raw SPSS files, reconstructed datasets or unpublished result tables. Access to data is subject to the study team's ethics and institutional governance. Do not upload restricted data, even to private branches, GitHub Issues or Actions. See [data access](docs/data-access.md) and [security guidance](SECURITY.md).

## Citation and release status

This is a private pre-release repository, not a final archival release. Cite an approved tagged version and persistent identifier when available. The corresponding author and study team must approve the author list, code licence, data-access wording and public release before submission or publication. See [citation guidance](docs/citation.md).

For methodological or software queries, contact the study team through the corresponding author or repository maintainer. Do not submit clinical data in an issue.
