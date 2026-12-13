# Statistical analysis

The methods documented here describe the implemented final analysis of a hospital-based case-control study of 168 adults in southern Nigeria. They are not a prospectively registered protocol. Both investigations use the same participants. The primary and secondary analysis labels distinguish the two investigations, not the hierarchy of statistical models within either investigation.

| Document | Scope |
| --- | --- |
| [Study design](study_design.md) | Analytical population, group matching and interpretation |
| [Data preprocessing](data_preprocessing.md) | CTQ-SF and GHQ-12 scoring, variable coding, missingness and reliability |
| [Primary analysis (Paper 1): Psychiatric case status](primary_analysis_statistical_methods.md) | Primary, secondary, exploratory and sensitivity models |
| [Secondary analysis (Paper 2): Childhood circumstances](secondary_analysis_statistical_methods.md) | Descriptive and adjusted category contrasts |
| [Statistical model specifications](statistical_model_specifications.md) | Firth estimation, profile inference, reliability and multiplicity |
| [Statistical validation](statistical_validation.md) | Numerical tolerances, independent R fitting and computational verification |

## Executable implementation

| Component | Source |
| --- | --- |
| Data export and reconstruction | [R exporter](../scripts/export_sav_codes.R), [reconstruction runner](../scripts/reconstruct_sav_local.py), [source reconstruction](../code/historical_base/01_reanalyse.py) |
| Final statistical models | [model runner](../scripts/refit_profiles_local.py), [profile fitting function](../code/profile_validation/profile_robustness.py) |
| Independent R validation | [principal contrasts](../code/profile_validation/06_profile_validation.R), [additional contrasts](../code/additional_models/07_additional_validation.R), [final contrasts](../code/final_reporting/08_validate_final_profiles.R) |
| Reliability and crude models | [R source audit](../code/historical_base/03_validate_in_R.R), [reporting runner](../scripts/build_reporting_local.py) |
| Tables and figures | [table formatter](../code/final_reporting/09_prepare_tables.py), [figure builder](../scripts/build_figures_local.py), [renderer](../scripts/reproduce_figures_local.py) |
| Complete analysis | [master runner](../scripts/run_pipeline_local.py), [execution guide](../docs/integrated-pipeline.md) |

The master runner selects the final methods. Standalone historical sources contain superseded analyses retained for provenance only. See the [validation record](../docs/validation-record.md) and [source manifest](../code_manifest.csv). No participant data or restricted results are distributed; see [data access](../docs/data-access.md).
