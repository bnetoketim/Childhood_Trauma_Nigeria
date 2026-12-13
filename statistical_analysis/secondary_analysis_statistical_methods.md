# Secondary analysis (Paper 2): Family and community correlates of childhood maltreatment

## Objective and sample

The investigation describes reported childhood family, household and community circumstances and their associations with childhood maltreatment. It pools the same 168 participants as the case–control investigation (84 in each clinical group). The primary binary outcome is at least one of the five CTQ-SF domains meeting the study threshold. The fourteen factors and their reference categories are defined in [preprocessing](data_preprocessing.md).

## Descriptive analysis

Participant characteristics are summarised by composite status. For each circumstance category, report the number meeting and not meeting the composite threshold, denominator, proportion and pointwise Wilson 95% interval in the pooled sample and separately in each clinical group. Pooled percentage-point differences compare a non-reference category with its reference; these are descriptive differences, not adjusted or causal risk contrasts. Clinic-stratified heatmaps retain denominators and small-denominator indicators.

## Adjusted contrasts

Ten binary factors contribute one contrast each; four three-category factors contribute two each, for 18 category-versus-reference contrasts. The first category of each factor is the reference. Each contrast restricts observations to the reference category and the category being compared, with an indicator for the non-reference category.

Fit unconditional Firth logistic regression for the composite outcome, adjusting for age (per 10 years, centred at 35), sex and clinical group. Each adjusted odds ratio compares those two categories conditional on these covariates. The other childhood factors do not enter simultaneously. For three-category factors the reported contrast is not a coefficient extracted from a single model fitted to all three categories.

Three invalid zero household-size entries are omitted only for that factor. Unknown caregiver history remains a response category. Model denominators follow the relevant category restrictions and complete observations.

## Exploratory and sensitivity analyses

Repeat the 18 contrasts separately for each of the five binary domain indicators, yielding 90 exploratory contrasts with the same adjustment variables. These describe domain-specific patterns rather than identify independent causal effects. Repeat all 18 composite contrasts using the four-domain definition excluding physical neglect. This post-hoc sensitivity analysis addresses measurement limitations and does not replace the primary outcome.

## Inference and interpretation

Report adjusted odds ratios, pointwise 95% penalised profile-likelihood intervals and penalised likelihood-ratio p-values. Apply Benjamini-Hochberg correction separately to the 18 primary composite contrasts, all 90 exploratory domain contrasts as one family, and the 18 four-domain sensitivity contrasts. Significance uses unrounded q-values strictly below 0.05.

Sparse categories and wide intervals require caution. Clinical-group adjustment estimates conditional associations within this selected clinical sample; it does not recover population prevalence, incidence or causal effects. See [study design](study_design.md).

## Implementation

[Factor definitions and model fitting](../scripts/refit_profiles_local.py), [principal and exploratory R comparisons](../code/profile_validation/06_profile_validation.R), [four-domain R comparisons](../code/additional_models/07_additional_validation.R), and [descriptive and reporting runner](../scripts/build_reporting_local.py). The [figure register](../docs/figure-register.md) identifies the descriptive and adjusted association figures. See [model specifications](statistical_model_specifications.md).
