# Data preprocessing and variable definitions

## Source and integrity

R foreign reads the original SAV with value labels disabled. The restricted export selects 86 coded fields from 211 source fields for 168 participants and excludes free-text fields. Source serial uniqueness, clinical codes, ordered CTQ/GHQ item blocks and numeric conversion are checked. The reconstructed key combines a renumbered recorded identifier and clinical group; original serial numbers are excluded. The resulting analytical dataset contains 47 variables. The identifiers do not establish individual matching.

## CTQ-SF

The ordered 28-item source block is coded 0-4. The substantive scoring adds one to each code and reverses items 2, 5, 7, 13, 19, 26 and 28 using 6 minus the resulting score. Positions below use one-based indexing within that block.

| Domain | Code | Item positions | Study threshold |
| --- | --- | --- | ---: |
| Physical abuse | PA | 9, 11, 12, 15, 17 | ≥9 |
| Emotional abuse | EA | 3, 8, 14, 18, 25 | ≥12 |
| Sexual abuse | SA | 20, 21, 23, 24, 27 | ≥8 |
| Physical neglect | PN | 1, 2, 4, 6, 26 | ≥9 |
| Emotional neglect | EN | 5, 7, 13, 19, 28 | ≥14 |

Domain scores sum five items (5-25). Binary flags indicate score at or above the specified threshold. The total is the sum of 25 substantive items (25-125); the composite is any positive flag and burden is the number of positive domains (0–5), not the number of events. The post-hoc four-domain definition excludes PN. Computed scores and grades are audited against stored codes; flags, composite and burden must agree. Stored severity codes do not replace item-derived scores.

GHQ-12 totals count recorded item codes ≥2, only when all 12 responses are present; the control totals must be below 4. The minimisation/denial index counts code 4 at source positions 10, 16 and 22, only when all three are present. Neither index is an adjustment variable in the final regressions.

## Covariates

Clinical group uses CaseControlReversed (0 = control, 1 = case). Age is in years and enters regression as (age − 35)/10. Sex uses the numeric Gender code (0 = male, 1 = female). Education is dichotomised at source code ≥3; income at ≥70,000 NGN monthly. Marital status, ethnicity, previous mental illness, family history and emotional stress retain the recorded codes. Alcohol and drug-use recodes are retained for source provenance but omitted from final regression adjustment and concise descriptive tables. Adult covariates are not selected by bivariate significance.

## Childhood circumstance definitions

The first category is reference code 0. Subsequent categories follow the order listed; source categorical codes are retained except where an explicit recode is shown.

| Analytical variable | Source field | Categories / recoding |
| --- | --- | --- |
| family_structure | Family_Type | Monogamous; other structures (source >0) |
| household_size | HouseholdNos | 1–5; 6–10; >10; nonpositive values excluded |
| domestic_work | House_help | No; yes |
| special_needs | Special_needs_child | No; yes |
| caregiver_trauma | Abused_parents | No; yes; unknown |
| parent_substance | Parents_subst_abuse | No; yes |
| religiosity | Religious_family | None/occasional; often/always (source ≥2) |
| possession_belief | Evil_spirit_children | No; yes |
| discipline | Unfair_discipline | No; yes |
| monitoring | Parental_monitoring | Low; moderate; high |
| household_poverty | Poverty | Comfortable/rich; poor/very poor (source <2) |
| community_support | Community_support | None/little (≤1); some (>1 to ≤2); much/very plentiful (>2) |
| community_crime | Crime_community | No; yes |
| community_poverty | Poor_community | No; yes |

Three zero household-size values are excluded only for that factor (165 available records). Unknown caregiver history is a separate response, not missingness. These labels describe recorded responses, not independently verified exposures.

## Missingness and reliability

Substantive CTQ items must be finite and within 1-5. Domain flags and model covariates are complete in the validated dataset. GHQ and denial totals remain missing when any constituent response is missing; no item prorating or multiple imputation is performed. Models use complete observations for their outcome, contrast and adjustment variables, with category-specific sample restrictions.

Cronbach's alpha is calculated for each five-item domain in the full sample and each clinical group. Reported intervals use the original R procedure: seed 20261206, 1,000 participant-level bootstrap resamples per domain/group, 2.5th and 97.5th percentiles, with undefined resample estimates omitted. Negative limits are retained. Python reconstruction bootstrap estimates are diagnostics, not the reported R intervals. Low physical-neglect reliability, particularly in cases, motivates a post-hoc four-domain sensitivity analysis without removing PN from the primary definition.

## Implementation

[Export](../scripts/export_sav_codes.R), [reconstruction](../scripts/reconstruct_sav_local.py), [pre-model scoring code](../code/historical_base/01_reanalyse.py), [independent source audit and R bootstrap](../code/historical_base/03_validate_in_R.R), [reporting runner](../scripts/build_reporting_local.py). The original source audit verifies CTQ scores and flags, age and sex, and all fourteen circumstance codes. See [validation](statistical_validation.md).
