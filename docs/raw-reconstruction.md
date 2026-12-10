# Original SPSS to analytical input

## Scope

This is the first gate of the maintained raw-to-publication workflow. The original SPSS file is read locally using R foreign, with value labels disabled, and the required coded columns exported to a private temporary file. The Python entry point executes the original checksum-verified pre-model reconstruction block from code/historical_base/01_reanalyse.py, stopping at the reconstructed input export. The original code remains unchanged. No historical paired or Wald regression is executed by this gate.

The export expects 168 records, 211 source fields, the original ordered CTQ and GHQ item blocks and 84 participants per clinical group. It selects 86 coded fields, not free-text variables. Recorded pair identifiers are used only for data linkage and integrity, not as evidence of individual recruitment matching. The gate retains the original CTQ scoring and domain thresholds, GHQ scoring, denial coding and fourteen childhood circumstance variables. The historical household-zero decision is retained. See analysis-decisions.md for final scientific reporting.

## Execution

Activate the validated table virtual environment, then run from the repository root:

    python scripts/reconstruct_sav_local.py --sav "/private/study/original.sav" --reference /private/frozen/validation/analysis_input_reconstructed.csv --output /private/new-reconstruction-run

Rscript and the R package foreign are required. The output directory must not exist and must be outside the Git checkout. The original SAV is never modified. The temporary coded export is automatically removed at the end of the export/reconstruction block. The reconstructed records, CTQ discrepancy audit, reliability diagnostics and reconstruction report remain restricted local outputs. Do not commit or share them in GitHub.

## Acceptance and evidence

The comparison checks the full reconstructed schema, 168 unique record-linkage keys, exact numeric values and missingness in all 47 columns, and separately reports whether original row order matches. Any value discrepancy stops the gate. Row-order differences require examination before deterministic bootstrap comparisons. The reference is used solely for comparison, not to build the reconstructed dataset. Stored CTQ score and severity discrepancy counts are preserved for audit rather than forcing those historical codes to replace independently computed values.

Preparation test: the Python reconstruction and comparison were executed using an 86-column projection of the original coded export. All 168 records and 47 columns matched exactly, with identical row order. The actual original SAV and R runtime were unavailable in the setup environment. The original SAV export has not yet been executed; do not claim raw-to-input validation until the local run passes.

A successful gate does not by itself prove raw-to-publication reproducibility. The later workflow must generate all final model, reporting and plotting inputs from the newly reconstructed records, then compare them with frozen outputs; frozen results must never serve as newly generated results.

## Original SAV validation completed — 10 December 2026

The maintainer supplied local terminal evidence that the original SAV was successfully read using foreign 0.8.91. The restricted coded export contained 168 records, 84 per clinical group. All 47 reconstructed columns matched the frozen reference exactly after key alignment, including missingness; original row order was identical. The 26 archived-source integrity checks passed. No regression models were executed and no original files were modified. This is a source-to-input verification, not a new downstream model fit. The local reconstruction report and derived records remain in authorised storage.
