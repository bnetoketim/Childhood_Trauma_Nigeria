# Integrated SPSS-to-publication workflow

The master runner executes reconstruction, model fitting, table generation and figure generation in a single new private workspace, followed by comparison with the reviewed figure candidates. Reference data are used for verification, not to construct new estimates.

## Required inputs

- Original SAV file.
- Authorised base, consistency, addendum and final comparison packages extracted under the reference directory.
- Authorised figure reference inputs and artwork in the project directory (see [figure register](figure-register.md)).
- Previously reviewed complete nine-figure run.
- Validated table and figure Python environments and R installation (see [software environment](software-environment.md)).

## Execution

From a clean checkout:

```bash
/path/to/table-env/bin/python scripts/run_pipeline_local.py \
  --project-root /path/to/authorised-study \
  --sav /path/to/original.sav \
  --references /path/to/comparison-files \
  --reviewed-figures /path/to/reviewed-figure-run \
  --table-python /path/to/table-env/bin/python \
  --figure-python /path/to/figure-env/bin/python \
  --output /path/to/new-integrated-run
```

The runner checks the checkout, installed direct dependencies and R versions. It records source and analytical-input fingerprints, stops on failed checks, and retains the private workspace for authorised inspection. It does not install packages or modify source files.

## Outputs

| Output | Contents |
| --- | --- |
| 01_reconstruction | Reconstructed analytical records and diagnostic checks |
| 02_profiles | Fresh estimates and independent R validation |
| 03_reporting | Reporting inputs, display CSVs and Word table collections |
| 04_figures | Fresh plotting inputs and figure candidates |
| environment | Python package inventories, platform and R session/package information, Git commit |
| pipeline_report.json | Stage results, lineage and validation summary |
| candidate_comparison.json | Candidate PNG comparison results |

## Validation and scope

The integrated execution passed on 11 December 2026 using commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`. All four computational stages passed, including 145 Python and 145 independent R comparisons, 290 table assertions, 22 identical display CSVs, four Word collections, 13 plotting inputs and nine figures. All nine decoded PNGs matched the previously reviewed candidates. The source file remained unchanged. See [validation record](validation-record.md).

The tested commit identifies the exact computational baseline. Subsequent editorial changes are documented in the [changelog](../CHANGELOG.md). Authorised comparison packages remain necessary for verification. Independent installation on a new machine and binary Word/PDF/TIFF equivalence have not been established. All outputs are restricted local files and must not be committed.
