# Fresh publication reporting tables

The maintained runner uses the verified SAV reconstruction and successful fresh profile-refit workspace to construct the required table inputs. It checks the source and reconstruction fingerprints and successful Python/R validation summaries. It recomputes group characteristics, CTQ domain and burden summaries with Wilson intervals, co-occurrence, exact patterns and childhood circumstance proportions. It uses the archived R source-audit/bootstrap procedure and original crude GLM function on local source data (no historical paired regressions). The R bootstrap is required because the frozen reliability intervals came from R, not the different Python bootstrap. The default original R GLM fitting convention is retained for the crude Wald intervals. The fresh validated R profiles supply the main and sensitivity estimates; the fresh Python final reference supplies continuous profile reporting, as in the archived formatter. The historical formatter 09_prepare_tables.py remains unmodified.

## Run

Activate the validated table environment and run from the repository root:

    python scripts/build_reporting_local.py --sav /private/original.sav --reconstruction /private/completed-reconstruction --profiles /private/completed-profile-refit --references /private/R_analysis --output /private/new-reporting-run

The output must be new and outside the checkout. The references directory must contain Okeke_Stage7_PreFreeze with the 22 original display CSVs. Frozen table values are not used to assemble the fresh results; reference CSVs are accessed only after generation for comparison. The original SAV is not changed. The temporary R source-audit workspace is automatically removed; derived data and reporting tables remain restricted local outputs.

## Acceptance and limitations

Require 290 passing assertions, 22/22 byte-identical display CSVs and four regenerated Word collections. In the setup environment the assembly and formatter passed using archived R diagnostic/profile results as test stand-ins. An initial closed-form crude CI produced a single rounded endpoint discrepancy; the maintained runner instead reuses the archived R GLM procedure. All 22 tables matched in the proxy test with the archived crude outputs. R was unavailable in that environment; the fresh local R diagnostics and combined fresh-output run remain untested. Word collections are historical-format reproducibility outputs, not replacement submission manuscripts; their archival headers/notes may predate later validation. Binary Word equivalence is not claimed. Fresh figure-input construction and one-command integration remain separate tasks. Never commit clinical data or generated reporting outputs.

## Local SAV-derived reporting completed — 10 December 2026

The maintainer supplied terminal evidence of a successful run against the verified SAV reconstruction and fresh validated profiles. The original source CTQ and 14 factor codes agreed, all 290 assertions passed, all 22 display CSVs were byte-identical, and all four Word collections regenerated. Frozen results were not used to assemble the tables. No original files changed. The generated Word collections remain reproducibility outputs, not replacement manuscripts.
