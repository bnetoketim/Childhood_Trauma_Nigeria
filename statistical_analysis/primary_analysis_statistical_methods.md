# Primary analysis (Paper 1): Childhood trauma and psychiatric case status

## Objective and estimand

The principal estimand is the age- and sex-adjusted odds ratio for psychiatric case status comparing participants with at least one CTQ-SF domain meeting its study threshold with those with none. The outcome is psychiatric case status (1 = case, 0 = general outpatient control). Group-level matching is addressed by covariate adjustment, not by conditioning on assigned record identifiers.

## Descriptive analysis

Participant characteristics are summarised by clinical group using counts, percentages and appropriate continuous summaries. Age is described by mean and standard deviation and, where relevant, median and interquartile range. Domain and total scores are summarised using medians and quartiles. The composite and each domain are described by threshold-positive counts, proportions and pointwise Wilson 95% confidence intervals. Domain burden is summarised at each count from zero to five. Co-occurrence matrices describe joint threshold-positive counts; exact binary patterns describe mutually exclusive domain combinations.

Cronbach's alpha and bootstrap intervals are calculated as described in [preprocessing](data_preprocessing.md). Adult characteristics are descriptive, not bivariate confounder-selection tests.

## Regression specifications

All adjusted models use unconditional Firth logistic regression.

| Analysis | Explanatory variable or contrast | Adjustment |
| --- | --- | --- |
| Primary composite | Any of five domains vs none | Age and sex |
| Secondary separate domains | Each of five domain flags in a separate model | Age and sex |
| Categorical burden | Indicators for 1, 2–3 and 4–5 domains, zero reference | Age and sex |
| Continuous burden | Count of positive domains | Age and sex |
| Continuous total score | Total substantive CTQ score per 10 points | Age and sex |
| Exploratory mutually adjusted domains | All five domain flags together | Age and sex |
| Prior illness sensitivity | Any of five domains vs none, excluding six controls reporting previous mental illness | Age and sex |
| Post-hoc four-domain composite | Any of PA, EA, SA and EN vs none | Age and sex |
| Post-hoc four-domain burden | Count of positive PA, EA, SA and EN domains | Age and sex |

The categorical burden indicators enter one model jointly. The primary models retain the full analytical population; exclusion of controls with previous illness is a sensitivity analysis, not a change in eligibility. Mutually adjusted coefficients condition on the other measured domains and are not independent causal effects.

Crude associations for the composite and each domain are estimated with ordinary maximum-likelihood logistic regression using R GLM and Wald intervals. Adjusted principal estimates instead use Firth penalisation and profile-likelihood inference.

## Inference

Report odds ratios, pointwise 95% penalised profile-likelihood intervals and penalised likelihood-ratio p-values. Benjamini–Hochberg correction is applied across the five separate domain tests and separately across the five mutually adjusted coefficients. The primary composite, burden, continuous score and sensitivity contrasts use pointwise inference and are not pooled into these domain families. Decisions use unrounded values. The continuous models assume linear log-odds relationships over the coded scales, not a demonstrated causal dose–response mechanism.

## Implementation

[Final model runner](../scripts/refit_profiles_local.py), [principal R comparisons](../code/profile_validation/06_profile_validation.R), [additional R comparisons](../code/additional_models/07_additional_validation.R), [final R comparisons](../code/final_reporting/08_validate_final_profiles.R), and [descriptive and reporting runner](../scripts/build_reporting_local.py). The [figure register](../docs/figure-register.md) identifies the publication figures. See [model specifications](statistical_model_specifications.md) for estimation equations and [study design](study_design.md) for interpretation.
