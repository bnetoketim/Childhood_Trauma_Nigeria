# Integrated SAV-to-publication execution

The four maintained stages have each passed on the authorised local machine. The master runner executes them consecutively in one new private workspace. It uses the same original SAV and existing authorised comparison references; frozen values are used for verification, not as substitutes for newly calculated estimates or plotting data. The previously reviewed Stage10B figure run is a comparison reference only. No paired regression is fitted.

## Run

From a clean repository checkout, with both validated Python virtual environments and R installed:

    python3 scripts/run_pipeline_local.py \
      --project-root /private/study \
      --sav /private/study/original.sav \
      --references /private/study/R_analysis \
      --reviewed-figures /private/completed-reviewed-figure-run \
      --table-python /private/table-env/bin/python \
      --figure-python /private/figure-env/bin/python \
      --output /private/new-integrated-run

The references directory must contain the extracted analytical comparison packages required by each maintained stage, and the project root must provide the original figure comparison inputs and approved reference artwork (see fresh-figures.md and figure-register.md). Specify the previously scientifically reviewed complete nine-figure run, not an arbitrary or failed latest directory. The runner checks a clean checkout, direct Python dependency versions, R 4.6.1, foreign 0.8.91 and logistf 1.26.1 before creating the workspace. It does not install or alter dependencies.

## Outputs and acceptance

- 01_reconstruction: 168 x 47 analytical input, exact agreement with the frozen reference.
- 02_profiles: 145 fresh Python comparisons, 145 independent R comparisons, zero recorded R warnings.
- 03_reporting: 290 assertions, 22 identical display CSVs, four regenerated Word table collections.
- 04_figures: 13 fresh plotting input comparisons, nine renders.
- environment: actual Python inventories and platform/version, R session/package inventory and Git commit.
- pipeline_report.json: stage status, lineage and count checks, candidate comparison summary.
- candidate_comparison.json: decoded RGB identity between new and previously reviewed candidate PNGs.

A failing gate stops subsequent execution and retains the private workspace. Candidate comparison checks the input, PNG and render-script fingerprints of both runs, requires the same reference and render-script hashes, and checks decoded RGB identity. A non-identical candidate is flagged for further visual review, not counted as automatic visual acceptance or an analytical error. No PDF/TIFF binary equivalence is claimed. Original artwork remains authoritative. All output directories contain or may contain confidential data; never commit them, even to private branches.

The orchestrator passed syntax and synthetic stub-based success/fail-stop tests, not real integrated execution. The separate local gates passed, but the master invocation must still be verified against the original study inputs. Environment captures do not constitute hash-locked cross-platform installation specifications. The repository remains a private pre-release; governance and study-team approval are separate release requirements.
