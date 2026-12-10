# Local execution guide

## Principles

Run restricted analyses only on an authorised local machine. Keep all inputs and generated outputs outside this checkout. Use a new private directory for each run; preserve original archives. The repository contains historical source files, some of which produce superseded outputs. Only the final reporting rules in analysis-decisions.md are authoritative.

## Environment

See software-environment.md. The known numerical validation environment was R 4.6.1 and logistf 1.26.1. The recovered Python scripts require Python 3.13.5 and the packages listed in requirements.txt. For publication-table reproduction, requirements-table-test.txt records the direct versions used in the successful regeneration test. These lists are not complete transitive dependency locks.

## A. Verify the repository without clinical data

From the repository root:

    python3 scripts/check_code.py
    bash -n scripts/revalidate_local.sh
    bash -n scripts/rebuild_tables_local.sh

## B. Repeat the 145 numerical comparisons

Place the following original packages or their extracted directories in a private input directory. The extracted directory names are the archive names without `.zip`, except `Okeke_Stage6_Consistency_Audit.zip`, which extracts to `Okeke_Stage6_Consistency`.

- Okeke_Complete_Reanalysis.zip
- Okeke_Stage6_Consistency_Audit.zip
- Okeke_Stage6_Addendum.zip
- Okeke_Stage7_PreFreeze.zip

Run:

    bash scripts/revalidate_local.sh /private/inputs /private/new-validation-run

The script verifies logistf version, copies extracted inputs or unpacks archives into a new directory, executes three R scripts and asserts all 145 comparisons pass with zero warnings. Review the CSV summaries and session records generated in the local output directories. On 10 December 2026 the three R scripts were successfully executed from a clean GitHub checkout using private copies of the extracted inputs, with all 145 checks passing and zero recorded warnings. The revised dual-input wrapper has not yet been run end-to-end on that machine.

## C. Regenerate the publication display tables

Required packages or their corresponding extracted directories:

- Okeke_Complete_Reanalysis.zip
- Okeke_Stage6_Validated_Reporting.zip
- Okeke_Stage7_PreFreeze.zip

Create a local virtual environment outside the checkout, activate it, install the direct test dependencies and check the installation. From the repository root, for example:

    python3 -m venv /private/okeke-table-env
    source /private/okeke-table-env/bin/activate
    python -m pip install -r requirements-table-test.txt
    python -m pip check

The reference Python version was 3.13.5. A different 3.13 patch release may be used for the local test; record the actual version and check the resulting tables rather than assume equivalence. The direct requirements do not lock transitive dependencies. The runner checks imports before creating a workspace or copying clinical inputs.

With the virtual environment still active, run:

    bash scripts/rebuild_tables_local.sh /private/inputs /private/new-table-run

The wrapper regenerates tables from the frozen validated reporting inputs. It compares every display CSV byte-for-byte to its reference and verifies 290 successful assertions. It does not process original raw data. The extracted-directory route was successfully executed on macOS on 10 December 2026 in a Python 3.13.7 virtual environment with the five pinned direct dependencies. All 290 assertions and 22 byte comparisons passed. The first attempt without pandas was resolved by creating the isolated environment. Word output is generated but not compared at the binary level.

## D. Historical raw-data reconstruction

With authorisation, export the unchanged Source_codes worksheet of the coded workbook as CSV (all original headers and numeric codes preserved). From the repository root:

    python code/historical_base/01_reanalyse.py /private/source.csv /private/new-base

This original source also generates obsolete paired/Wald results, retained solely as provenance. Do not report those estimates. The underlying ID alignment is a data-integrity check, not evidence of individual matching.

To repeat the original independent R base audit, change directory into the newly generated base and invoke the absolute repository path to code/historical_base/03_validate_in_R.R; optionally supply the original SAV or coded workbook path. This is the historical data/reconstruction audit, not the final statistical reporting method.

The later profile-reference Python and R scripts in code/profile_validation/, code/additional_models/ and code/final_reporting/ use the archived intermediate table layouts. Their arguments and required inputs are documented in the original code. Connecting the reconstructed base to every final reporting table without using frozen intermediate packages remains a release prerequisite.

## E. Figures

Consult figure-register.md for selected artwork and exact source availability. Copy the appropriate original script into a private scratch folder with the corresponding archived CSV inputs. Do not commit input or output files, including individual-score files. The earlier-palette scripts are not the final selected artwork. All nine final figures need a documented regeneration/comparison before a full reproducibility claim.
