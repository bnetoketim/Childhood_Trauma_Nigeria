# Pre-release checklist

## Verified

- [x] Private repository created and source imported.
- [x] 26 original R/Python sources verified against archive provenance manifest.
- [x] 145 independent coefficient comparisons passed in the original local validation.
- [x] Repeated all 145 comparisons from a local GitHub checkout on 10 December 2026 using extracted analytical inputs; zero recorded warnings (maintainer-supplied terminal evidence).
- [x] Table generation retested: 290 assertions and 22 matching display CSVs.
- [x] Repeated publication-table generation from the local GitHub checkout on 10 December 2026: 290 assertions passed, 22 byte-identical CSVs and four Word table collections regenerated (maintainer-supplied terminal evidence).
- [x] Group-matched design and final statistical decisions documented.
- [x] No participant-level datasets, result tables or figures included in the source import.

## Required before claiming complete reproducibility

- [x] Locate the original local polished Figure 1 source and earlier P2 plotting sources; record source inventory and capture local environment inventories.
- [x] Recover and checksum-verify the original P1 Figure 1 source; preserve both original earlier P2 sources and construct candidate final-layout adaptations.
- [x] Render eight selected figure candidates in the setup environment; four PNGs match exactly.
- [x] Complete macOS rendering for all nine candidates, including P2 Figure 2 with cmcrameri 1.9; four exact decoded RGB matches (maintainer-supplied terminal evidence).
- [x] Inspect five non-identical local comparison PNGs; confirm all reference panels and accept scientific-content visual equivalence. Retain approved artwork.
- [x] Verify archived plotting aggregates against the frozen reporting tables (24 proportions and Wilson intervals, three ORs and intervals, 18 contrasts and 96 heatmap cells).
- [x] Run the read-only audit against the exact Mac scratch inputs and recorded figure hashes; nine fingerprint sets and all five numerical audits passed (maintainer-supplied terminal evidence). Full-resolution vector and TIFF equivalence is not claimed.
- [x] Prepare raw-source reconstruction gate and test its Python reconstruction on the original coded export (168 × 47 exact agreement).
- [x] Execute the actual original SAV import and reconstruction gate locally; all 168 × 47 values and missingness agree exactly, original row order retained (maintainer-supplied evidence).
- [x] Prepare fresh seven-family profile refitting; all 145 Python contrasts passed frozen comparison in the setup environment.
- [x] Execute fresh profile refitting using the local SAV-derived reconstruction and independently validate all 145 contrasts with logistf; 145/145 Python and 145/145 R comparisons passed, zero recorded warnings.
- [x] Prepare reporting-table assembly; proxy integration test using archived R outputs passed 290 assertions and 22 byte comparisons.
- [x] Execute fresh SAV-derived reporting-table assembly including original R bootstrap and crude GLM; 290 assertions and 22 byte comparisons passed, four Word collections regenerated.
- [x] Consolidate the successive gates from raw reconstruction to validated reporting tables without frozen results used for calculation.
- [x] Prepare fresh plotting-input construction; 13/13 archived-input comparisons passed in a preparation test.
- [x] Execute fresh plotting-input construction and all nine renderings locally; 13/13 comparisons passed and nine candidates rendered (maintainer-supplied evidence).
- [x] Prepare a single-command runner and test sequencing/fail-stop behaviour with synthetic stubs.
- [x] Directly compare newly generated candidate PNGs against the previously reviewed local run: 9/9 decoded RGB comparisons exactly identical, no additional visual review flagged (maintainer-supplied terminal evidence).
- [x] Consolidate and verify a single-command end-to-end run on 11 December 2026 at commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`; all four computational gates and candidate comparison passed.
- [x] Verify execution from a clean checkout on an authorised machine and capture both Python inventories, R session/package inventory and Git commit.
- [ ] Review the captured package inventories and document version specifications; independent recreation of the full environments and hash locking remain unverified.
- [x] Confirm that the revised dual-input table wrapper executes successfully with authorised extracted inputs on macOS.
- [ ] Optional legacy compatibility test: revised dual-input R wrapper itself; the three underlying R scripts passed through the integrated fresh-profile workflow. This is not a remaining gate for the validated master runner.
- [ ] Resolve outstanding author queries and verify final manuscript/table/figure consistency.

## Required before public archival release

- [ ] Study-team sign-off on code ownership, author metadata and licence.
- [ ] Ethics/consent and institutional data-sharing review.
- [ ] Disclosure review of any aggregate outputs, small cells, graphics and all Git history.
- [ ] Add approved citation metadata and licence.
- [ ] Create a versioned release and, if approved, deposit code-only release in a persistent archive.
- [ ] Insert stable code availability references in both manuscripts.

Keep repository private until these conditions are reviewed. This checklist is not an indication that ethics clearance or public data sharing has been granted.
