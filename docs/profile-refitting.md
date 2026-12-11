# Profile-likelihood modelling and validation

The refitting script derives model inputs from the verified reconstructed dataset. It uses the common profile-likelihood fitting function in the archived Python analysis sources and validates its results independently using R logistf. All final models are unconditional. See [statistical methods](analysis-decisions.md).

| Contrast family | Comparisons |
| --- | ---: |
| Psychiatric case status: separate domains | 5 |
| Childhood circumstances: any-domain outcome | 18 |
| Childhood circumstances: exploratory domain outcomes | 90 |
| Psychiatric case status: mutually adjusted domains | 5 |
| Psychiatric case status: four-domain sensitivity | 2 |
| Childhood circumstances: four-domain sensitivity | 18 |
| Final psychiatric case-status contrasts | 7 |
| Total | 145 |

These counts include repeated coefficient contrasts; they are not counts of distinct fitted models.

## Execution

Use the table environment and R logistf 1.26.1:

```bash
python scripts/refit_profiles_local.py --reconstruction /path/to/reconstruction --references /path/to/comparison-files --output /path/to/new-profiles
```

The comparison directory contains the extracted consistency, addendum and final profile packages named in the [execution guide](execution-guide.md). Frozen estimates are accessed after fitting for comparison. The factor-code dictionary generated for the R validator is not a descriptive result table.

Acceptance requires matching sample sizes and significance classifications, agreement on the log scale for odds ratios and limits within 0.001, and p/q-value agreement within 1e-12 plus 0.001 times the absolute reference value. All convergence checks must pass. The three R validators apply their documented tolerances and require 145 passing comparisons and zero recorded warnings.

## Validation

All 145 fresh Python contrasts and 145 independent R comparisons passed using SAV-derived records, including the integrated execution of 11 December 2026. These comparisons validate the computed quantities, not the absence of measurement error, confounding or other scientific limitations.
