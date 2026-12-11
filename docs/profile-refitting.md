# Profile-likelihood modelling and validation

The refitting script derives model inputs from the verified reconstructed dataset. It uses the common profile-likelihood fitting function in the archived Python analysis sources and validates its results independently using R logistf. All final models are unconditional. See [model specifications](../statistical_analysis/statistical_model_specifications.md).

The complete contrast inventory and independent acceptance tolerances are documented in [statistical validation](../statistical_analysis/statistical_validation.md).

## Execution

Use the table environment and R logistf 1.26.1:

```bash
python scripts/refit_profiles_local.py --reconstruction /path/to/reconstruction --references /path/to/comparison-files --output /path/to/new-profiles
```

The comparison directory contains the extracted consistency, addendum and final profile packages named in the [execution guide](execution-guide.md). Frozen estimates are accessed after fitting for comparison. The factor-code dictionary generated for the R validator is not a descriptive result table.

The runner stops on failed numerical comparisons, convergence checks or recorded R warnings. See the [statistical validation criteria](../statistical_analysis/statistical_validation.md#numerical-acceptance-rules).

## Validation

All 145 fresh Python contrasts and 145 independent R comparisons passed using SAV-derived records, including the integrated execution. These comparisons validate the computed quantities, not the absence of measurement error, confounding or other scientific limitations.
