# Childhood trauma and childhood circumstances in southern Nigeria — reproducibility code

Repository preparation for two independent publications derived from one hospital-based study. This code-only staging snapshot is not yet a fully tested release. Keep private during author review.

## Reproduce the numerical validation locally

The independently validated R environment was R 4.6.1 and logistf 1.26.1. Python analysis used Python 3.13.5, pandas 2.2.3, SciPy 1.17.0 and statsmodels 0.14.6. Other Python versions and exact environment locks remain to be recovered.

The original four analysis archives (containing sensitive or unpublished information) must be available in an authorised local directory, not in GitHub. Run:

```sh
python3 scripts/check_code.py
bash scripts/revalidate_local.sh "$HOME/Downloads" "$HOME/Documents/Dr_Okeke/R_analysis/GitHub_validation_run_01"
```

This runner extracts the four original packages to a new private workspace and reruns the three independent R validation scripts, checking 113, 25 and 7 coefficient contrasts. It compares to the frozen reference calculations and does not overwrite existing outputs. It is a numerical revalidation entry point, not raw-to-publication automation. It has been syntax-checked, but not executed end to end in the staging environment.

## Raw-data reconstruction and full publication pipeline

Historical base source is preserved verbatim, including early paired and Wald calculations that are **not** the final reporting analysis. For authorised local reconstruction, export the unchanged `Source_codes` workbook sheet as CSV and run `python code/historical_base/01_reanalyse.py /private/source.csv /private/new_base`. This creates restricted participant-level derivatives; do not commit them. Run the original base R validation in the new base folder with `Rscript /path/to/repository/code/historical_base/03_validate_in_R.R` (optional raw SAV path as documented in the original archive).

The independent profile reference script uses `new_base/R_validation`; run `python code/profile_validation/profile_robustness.py /private/new_base /private/stage6/QC`. The addendum Python script expects the original base ZIP, Stage 6 directory and output directory; it can be run with the original local archives. The final profile reference generator takes the base directory and Stage 7 QC output directory. The table generator expects the validated Stage 6 reporting directory, base directory and Stage 7 output directory (containing QC/P1_profile_reference.csv). Preserve source files and work on copies. The consolidation of Stage 6 reporting inputs still requires an explicit reproducible step and comparison to frozen outputs; do not claim a complete raw-to-final rerun until it has been implemented and tested.

## Repository contents

- `code/` — original recovered R and Python source, grouped by provenance and analytical status.
- `code_manifest.csv` — original archive/member and SHA-256 for each recovered source file.
- `scripts/` — static checks and local numerical validation runner.
- `docs/` — scientific decisions, data-access restrictions and figure recovery register.

The current repository kit does not contain manuscripts, raw/derived study data, Prism individual-score files, reference result tables or figures. See `docs/figure-register.md` for exact plot source gaps. A public release, data-access process, authorship/citation file, licence and permanent DOI require study-team approval.
