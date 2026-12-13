# Childhood trauma and childhood circumstances in southern Nigeria

Research software supporting two complementary clinical epidemiological investigations based on a hospital-based case–control study of 168 adults (84 psychiatric cases and 84 general outpatient controls).

## Research scope

| Investigation | Analysis |
| --- | --- |
| Childhood trauma and mental health disorders | Associations between Childhood Trauma Questionnaire–Short Form (CTQ-SF) thresholds, cumulative domain burden and psychiatric case status; age- and sex-adjusted unconditional Firth logistic regression. |
| Family and community correlates of childhood maltreatment | Childhood circumstance distributions and associations with threshold-positive CTQ-SF domains; age-, sex- and clinical-group-adjusted Firth logistic regression in the pooled clinical sample. |

Both investigations use the same study participants. Matching was by age and sex at group level; identifiers assigned subsequently do not represent individually recruited matched pairs. The reported analyses do not use pair-based inference. See the [statistical analysis](statistical_analysis/README.md) directory for detailed analytical definitions, manuscript-specific methods, model equations and independent validation.

## Statistical analysis

The scientific methodology is documented separately from the execution instructions. See [study design](statistical_analysis/study_design.md), [data preprocessing](statistical_analysis/data_preprocessing.md), [Primary analysis (Paper 1)](statistical_analysis/primary_analysis_statistical_methods.md), [Secondary analysis (Paper 2)](statistical_analysis/secondary_analysis_statistical_methods.md), [model specifications](statistical_analysis/statistical_model_specifications.md) and [statistical validation](statistical_analysis/statistical_validation.md).

## Reproducibility

The integrated workflow reconstructs the analytical dataset from the original SPSS file, fits the statistical models, validates estimates independently in R, and generates the reporting tables and figures.

| Validation component | Result |
| --- | --- |
| Analytical reconstruction | 168 records × 47 variables; exact values, missingness and row order |
| Python profile contrasts | 145/145 comparisons passed |
| Independent R profile contrasts | 145/145 comparisons passed; zero recorded warnings |
| Reporting tables | 290/290 assertions; 22/22 display CSVs byte-identical; four Word collections regenerated |
| Figure inputs and rendering | 13/13 plotting CSV comparisons; nine figures generated |
| Figure reproducibility | Nine decoded PNGs identical to previously reviewed candidates |

The complete workflow was executed on an authorised macOS arm64 machine on 11 December 2026. See the [validation record](docs/validation-record.md) for the tested commit, scope and limitations.

## Installation and execution

Python 3.13.7 and R 4.6.1 were used for integrated validation. Separate table and figure environments are specified in [software environment](docs/software-environment.md).

```bash
git clone https://github.com/bnetoketim/Childhood_Trauma_Nigeria.git
cd Childhood_Trauma_Nigeria
python3 scripts/check_code.py
python3 scripts/check_tracked_files.py
```

The [execution guide](docs/execution-guide.md) describes environment setup. The primary entry point is:

```bash
python scripts/run_pipeline_local.py \
  --project-root /path/to/authorised-study \
  --sav /path/to/original.sav \
  --references /path/to/authorised-comparison-files \
  --reviewed-figures /path/to/reviewed-figure-run \
  --table-python /path/to/table-env/bin/python \
  --figure-python /path/to/figure-env/bin/python \
  --output /path/to/new-private-run
```

This workflow requires authorised access to the study data and comparison files described in the [integrated pipeline guide](docs/integrated-pipeline.md). The reference files are used for verification, not as substitutes for newly calculated results. No study data are required for the static checks.

## Repository structure

| Path | Description |
| --- | --- |
| [statistical_analysis/](statistical_analysis/) | Scientific methodology, measurement, model definitions and independent statistical validation |
| [scripts/](scripts/) | Maintained execution, validation and figure generation entry points |
| [code/profile_validation/](code/profile_validation/) | Profile-likelihood estimation and independent R validation |
| [code/additional_models/](code/additional_models/) | Exploratory and sensitivity analyses |
| [code/final_reporting/](code/final_reporting/) | Final profile validation and table formatting |
| [code/figures/](code/figures/) | Plotting sources and figure-specific validation |
| [code/historical_base/](code/historical_base/) | Source reconstruction, historical analyses and methodological provenance |
| [code_manifest.csv](code_manifest.csv) | Archive provenance and SHA-256 fingerprints of original and distributed sources |
| [docs/](docs/) | Technical execution, computational provenance, software environment and data governance |

Historical analyses are retained for methodological provenance only. Their superseded paired and Wald-based estimates are not the final reported analyses. The integrated entry point selects the validated methods. See [figure provenance](docs/figure-register.md) for layout adaptations and artwork comparisons.

## Data availability and ethics

Individual clinical records, source datasets, individual-score plotting inputs and restricted result files are not distributed. Access is subject to study-team and institutional approval, applicable consent and data-protection requirements. See [data access](docs/data-access.md) and [security](SECURITY.md).

## Citation and licensing

See [citation guidance](docs/citation.md). Authorship metadata, software licensing and archival release require study-team approval. No licence or persistent identifier is asserted before that approval.
