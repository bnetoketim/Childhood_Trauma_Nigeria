# Local execution guide

## Principles

Run restricted analyses only on an authorised local machine. Keep all inputs and generated outputs outside this checkout. Use a new private directory for each run; preserve original archives. The repository contains historical source files, some of which produce superseded outputs. Only the final reporting rules in analysis-decisions.md are authoritative.

## Environment

See software-environment.md. The known numerical validation environment was R 4.6.1 and logistf 1.26.1. The recovered Python scripts require Python 3.13.5 and the packages listed in requirements.txt. For publication-table reproduction, requirements-table-test.txt records the direct versions used in the successful regeneration test. The macOS table package inventory is additionally preserved in requirements-table-macos-lock.txt (reported pip freeze --all); it is not a hash-locked or cross-platform environment specification.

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

Use a separate Python environment to preserve the successful table environment. From the repository root:

    python3 -m venv /private/okeke-figure-env
    source /private/okeke-figure-env/bin/activate
    python -m pip install -r requirements-figures.txt
    python -m pip check
    python scripts/reproduce_figures_local.py --project-root /private/study --output /private/new-figure-run

The project root is the local study directory containing R_analysis, Prism_analysis, Archive/Archive and Manuscript_1. The runner expects the original named input files in those directories, or the corresponding ZIP archives (see SPECS in the runner). P1 reference artwork is the V2 manuscript package; P2 reference artwork is from the validated reporting package. The profile-likelihood P2 S1 reference/input is not the earlier Wald-based Option E archive. Use --figure P1_Fig1 (repeat for several figures) for a targeted run.

Only the named required input members are copied into the new private output directory; all source archives and original results remain unchanged. The runner uses the archived source and documented scratch-only adaptations, and saves PNG, PDF and TIFF candidates, paired reference/candidate PNGs and figure_render_report.json. Four selected PNGs matched exactly in the setup environment; four others rendered with differences requiring review. The complete macOS run with cmcrameri 1.9 succeeded on 10 December 2026: all nine candidates rendered and four matched decoded RGB pixels. Five require visual and numerical review. Retain the approved artwork pending review. The figure inputs are frozen intermediate data, not independently recomputed from raw SPSS data by this runner. See figure-register.md for source and adaptation provenance. Do not upload the output directory, individual-score inputs, images or unreviewed reports to GitHub.

### Read-only post-render input audit

After a successful nine-figure run, keep the figure environment active and run:

    python scripts/verify_figure_inputs_local.py --project-root /private/study --run /private/completed-figure-run

This validates the reported nine-figure input, candidate/reference PNG and render-script fingerprints, then checks the five non-identical figure inputs against the frozen validated reporting tables (and final profile reference). It reads the existing workspace without regenerating or changing files. The numerical audit function has passed using the archived inputs. The complete local run audit awaits maintainer execution. No raw-data-to-figure analysis or vector/TIFF identity is implied.

## F. Maintained original SAV reconstruction gate

See [raw-reconstruction.md](raw-reconstruction.md). Unlike the historical full analysis, the maintained gate runs only the pre-model reconstruction block. Use the validated table environment and R with foreign installed. The gate requires the original SAV and the frozen reconstructed input (comparison only); it creates a new private workspace. The Python reconstruction has passed a coded-export projection test, but the original SAV export has not yet been executed in the setup environment.

The original SAV gate passed on macOS on 10 December 2026; see raw-reconstruction.md. Continue with [fresh profile refitting](profile-refitting.md) using that verified reconstruction workspace. The maintained refitting runner uses the reconstructed records, not frozen regression outputs, to calculate the profiles and generates its own factor-code dictionary. Frozen estimates are comparison references only. The fresh Python refit test passed against archived reconstructed records; the combined local Python/R run remains pending.

The local SAV-derived profile-refitting gate passed on 10 December 2026: 145/145 Python and 145/145 independent R comparisons, zero warnings. Continue with [fresh reporting table assembly](fresh-reporting.md) using the successful reconstruction and profile workspaces. The maintained runner requires the same SAV and table environment, generates original R reliability/crude diagnostics afresh and uses the fresh profile results. Frozen display tables are read only for comparison.

The fresh SAV-derived reporting gate passed locally on 10 December 2026. Continue with [fresh figure generation](fresh-figures.md), which requires the figure environment and completed reconstruction/reporting workspaces. Frozen plotting inputs are comparison references only in this mode.

## G. Integrated local execution

All four successive SAV-derived gates have passed on the authorised machine. See [integrated-pipeline.md](integrated-pipeline.md) for the master runner, explicit environment executables, reference inputs, private outputs and candidate comparison. The master orchestration passed synthetic stub tests, but the actual single-command run is not yet verified.

The master run subsequently passed on 11 December 2026 at commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`. The integrated runner is now the preferred authorised analysis route. All four stages and all nine decoded candidate comparisons passed. The earlier frozen-input wrappers remain available for provenance and targeted checks.
