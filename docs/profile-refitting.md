# Fresh profile-likelihood refitting

## Scope

The maintained runner refits the seven final profile-likelihood contrast families directly from the verified reconstructed analytical input. It checks the reconstruction report and reconstructed-file fingerprint. The explicit coding definitions match the archived analysis specification. The common Python fitting function is extracted from the three checksum-verified archived profile sources; their function ASTs must agree. All model fits are unconditional, with no artificial pair-based inference. The mutually adjusted model remains exploratory and the four-domain analyses remain sensitivity analyses.

| Family | Contrasts |
| --- | ---: |
| Paper 1 separate domains | 5 |
| Paper 2 any-domain | 18 |
| Paper 2 exploratory domains | 90 |
| Paper 1 mutually adjusted | 5 |
| Paper 1 four-domain sensitivity | 2 |
| Paper 2 four-domain sensitivity | 18 |
| Paper 1 final profile contrasts | 7 |
| Total | 145 |

These are coefficient contrasts, including repeated checks, not 145 independent models. BH correction is applied within the same prespecified families as the frozen analysis. The runner generates a factor-code dictionary for R validation; the file with the historical factor-proportion filename in the stage workspace is a dictionary only, not a complete descriptive table.

## Execution

Activate the validated table Python virtual environment and use R with logistf 1.26.1.

    python scripts/refit_profiles_local.py --reconstruction /private/completed-SAV-reconstruction --references /private/R_analysis --output /private/new-profile-run

The references directory contains the existing extracted Okeke_Stage6_Consistency, Okeke_Stage6_Addendum and Okeke_Stage7_PreFreeze directories. Frozen results are read only after new Python fitting, for comparison. The runner creates a new private directory outside the checkout, copies the verified reconstructed input there, fits profiles and compares them by explicit contrast keys. Counts and significance classifications must agree; odds ratios and limits must agree on the log scale within 0.001, and p/q values within 1e-12 plus 0.001 times the absolute reference value. All profile convergence checks must pass. It then invokes the three original R validators on the freshly generated outputs, retaining their original numerical tolerances and requiring 145 passing comparisons and zero recorded warnings. Output profile_refit_report.json records the comparison summaries and reconstructed input fingerprint. No participant data or outputs should be committed.

## Evidence and limitations

In the setup environment, all 145 fresh Python contrasts passed frozen comparison using the archived reconstructed dataset. R was not available there; the combined runner on the actual SAV-derived reconstruction is not yet tested. A successful local run will establish the link from SAV-derived records to the newly refitted profile contrasts and independent R results. It will not yet regenerate all final descriptive/diagnostic tables, plotting inputs, or publication files. The next maintained workflow must generate those from fresh data and estimates without substituting frozen reporting intermediates.

## Local SAV-derived refitting completed — 10 December 2026

The maintainer supplied terminal evidence that the maintained runner refitted all seven contrast families from the verified SAV-derived dataset and reproduced 145/145 frozen Python profile comparisons and 145/145 independent logistf comparisons. No warnings were recorded and no paired models fitted. BH significance classifications were preserved. These are repeated comparisons of the same contrast families, not 290 distinct models. Continue with the fresh reporting-table gate; the figure-input pipeline remains separate.
