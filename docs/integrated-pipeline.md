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

The orchestrator first passed syntax and synthetic stub-based success/fail-stop tests. The actual master invocation subsequently passed on the authorised macOS machine on 11 December 2026, using commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`. All four computational gates and nine candidate-to-candidate decoded RGB comparisons passed. The supplied terminal transcript reported a clean checkout, successful environment and tracked-file checks, identical SAV-derived analytical records, all 145 Python and 145 R comparisons (zero recorded warnings), all 290 table assertions, 22 byte-identical display CSVs, four Word collections, 13 plotting-input comparisons and nine rendered figures. Both sets of nine figure fingerprints passed. All nine new candidate PNGs exactly matched the previously reviewed candidates; no additional visual review was flagged. The approved artwork is unchanged. This is maintainer-reported local execution, not independent external replication. Environment captures do not constitute hash-locked cross-platform installation specifications. The repository remains a private pre-release; governance and study-team approval are separate release requirements.

## Validation baseline

Retain the successful private run directory and its pipeline report, comparison report and environment inventory together with the authorised source/reference packages. Use the tested commit for precise provenance. No further comprehensive rerun is required simply to update documentation. A materially changed analysis or newly installed environment should be validated again. Four candidates are pixel-identical to approved artwork; the other five were accepted for scientific content in the earlier visual review. The nine exact matches concern the previously reviewed candidates, not nine exact matches to the original approved artwork. Full-resolution PDF/TIFF equivalence and independent environment recreation are not established.
