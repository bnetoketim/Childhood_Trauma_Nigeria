# SPSS data reconstruction

The source export reads the original SAV using R foreign with value labels disabled. It selects 86 coded variables from 211 source fields for 168 participants; free-text fields are not exported. The Python entry point executes the checksum-verified pre-model reconstruction block in `code/historical_base/01_reanalyse.py`, without running the historical regression models.

The reconstruction retains item-derived CTQ-SF and GHQ-12 scores, domain indicators, demographic and clinical covariates, and fourteen childhood circumstance variables. Record identifiers are used for linkage and integrity checks only. Stored CTQ classifications are audited against independently computed scores. See [data preprocessing and variable definitions](../statistical_analysis/data_preprocessing.md).

## Execution

Use the table environment:

```bash
python scripts/reconstruct_sav_local.py --sav /path/to/original.sav --reference /path/to/reference/analysis_input_reconstructed.csv --output /path/to/new-reconstruction
```

The reference is used solely for comparison. The script checks schema, unique record keys, all numeric values and missingness, and original row order. It stops on discrepancies. The temporary coded export is removed automatically; derived records and diagnostics remain restricted. The original SAV is not modified.

## Validation

The original SAV was reconstructed on macOS using foreign 0.8-91. All 168 records and 47 analytical columns agreed exactly with the reference, including missingness and row order. This result was repeated in the integrated execution of 11 December 2026.
