# Statistical validation

## Independent implementation

The maintained Python runner constructs all profile contrasts from reconstructed records and verifies that the common fitting function has the same abstract syntax tree across three archived Python sources. Frozen estimates are used only for comparison after fitting. The independent R scripts formulate the corresponding regressions, fit them using logistf 1.26.1, calculate the profile estimates and applicable BH corrections, and record warnings. Both implementations use the same reconstructed records and analytical definitions.

| Contrast family | Python vs reference | R vs Python |
| --- | ---: | ---: |
| Case status: separate domains | 5/5 | 5/5 |
| Circumstances: primary composite | 18/18 | 18/18 |
| Circumstances: exploratory domains | 90/90 | 90/90 |
| Case status: mutually adjusted domains | 5/5 | 5/5 |
| Case status: four-domain sensitivity | 2/2 | 2/2 |
| Circumstances: four-domain sensitivity | 18/18 | 18/18 |
| Case status: final composite, burden, prior-illness exclusion and total-score contrasts | 7/7 | 7/7 |
| Total | 145/145 | 145/145 |

These are coefficient comparisons, including repeated fits/checks, not 145 distinct models. All independent R comparisons passed with zero recorded warnings.

## Numerical acceptance rules

| Comparison | Criterion |
| --- | --- |
| Reconstruction | Exact schema, numeric values, missingness and row order |
| Python ORs and limits vs reference | Matching sample size and keys, finite positive estimates, absolute log-scale difference <0.001 |
| Python p/q vs reference | Absolute difference ≤1e-12 + 0.001 × absolute reference value; unchanged BH classification |
| R principal/additional ORs and limits vs Python | Finite positive estimates; absolute log-scale difference <0.001 |
| R principal/additional p/q vs Python | Absolute difference ≤1e-6 + 0.001 × absolute Python value; unchanged BH classification where applicable |
| R final seven ORs and limits vs Python | Absolute difference ≤1e-6 + 0.0001 × absolute Python value |
| R final seven p-values vs Python | Absolute difference ≤1e-12 + 0.001 × absolute Python value |
| Profile convergence | Maximum absolute full and constrained gradients <1e-4 |
| R validation | Matching sample sizes, no recorded warnings |

## Reporting and figures

The reporting runner recomputes descriptive summaries, original R source diagnostics, reliability bootstrap intervals and crude R GLM estimates. It assembles final estimates from newly fitted, independently validated profiles. The formatter passes 290 assertions and compares 22 display CSVs byte-for-byte against authorised references. The figure builder checks 13 newly generated plotting inputs, including ordered labels, schema, flags, missingness and numerical agreement (relative tolerance 1e-6, absolute tolerance 1e-12).

The integrated execution passed on 11 December 2026, including nine rendered figures and nine exact decoded RGB matches to previously reviewed candidates. Four match the original approved PNG artwork exactly; five retain previously reviewed minor layout/raster differences. See the [technical validation record](../docs/validation-record.md) and [figure register](../docs/figure-register.md) for evidence and scope.

## Execution and limitations

[Master runner](../scripts/run_pipeline_local.py), [model runner](../scripts/refit_profiles_local.py), [principal R validation](../code/profile_validation/06_profile_validation.R), [additional R validation](../code/additional_models/07_additional_validation.R), [final R validation](../code/final_reporting/08_validate_final_profiles.R). See [integrated execution](../docs/integrated-pipeline.md) and [targeted profile refitting](../docs/profile-refitting.md).

The evidence establishes computational reproducibility on the tested authorised environment, not external replication, independent environment installation or absence of scientific bias. The repository does not distribute participant data or restricted comparison files.
