# Computational validation record

## Statistical validation

Executed independently using R 4.6.1 and logistf 1.26.1 on macOS. The source records are retained in authorised local archives.

| Comparison family | Checks | Passed | Recorded warnings |
| --- | ---: | ---: | ---: |
| Domain-specific psychiatric case models | 5 | 5 | 0 |
| Circumstances: any-domain outcome | 18 | 18 | 0 |
| Circumstances: exploratory domain outcomes | 90 | 90 | 0 |
| Mutually adjusted psychiatric case models | 5 | 5 | 0 |
| Four-domain psychiatric case sensitivity | 2 | 2 | 0 |
| Four-domain circumstances sensitivity | 18 | 18 | 0 |
| Final psychiatric case profile contrasts | 7 | 7 | 0 |
| **Total** | **145** | **145** | **0** |

The count represents coefficient comparisons, including repeated contrasts, not 145 independent fitted models. Numerical agreement covers the quantities tested in each script; absence of warnings does not establish absence of bias.

Source evidence: Okeke_Stage6_Complete_R_Validation.zip (113), Okeke_Stage6_Addendum_R_Validation.zip (25), Okeke_Stage7_R_Validation.zip (7). See scripts/revalidate_local.sh to rerun locally. The original statistical validation is distinct from testing a fresh GitHub checkout.

### Local GitHub-checkout reproduction — 10 December 2026

The repository maintainer cloned the repository, confirmed a clean working tree on main, and passed the 25-source manifest and Python syntax check. The three R validation scripts were then invoked directly from the checkout using private copies of the extracted analytical inputs. The maintainer supplied terminal output showing 113 principal, 25 additional and 7 final coefficient comparisons passed, all within the scripted numerical tolerances, with zero recorded warnings. R 4.6.1 and logistf 1.26.1 were confirmed. These results repeat the existing 145 checks; they do not represent additional independent contrasts. The archived input data and detailed local output are not distributed. This is evidence from the reported local execution, not a rerun from the raw SAV file or an independent external audit.

## Publication-table reproducibility

9 December 2026: the recovered 09_prepare_tables.py was executed in a fresh local workspace with copies of the frozen base, validated reporting and final table-reference archives. All 290 assertions passed, four Word table collections were generated, and all 22 display CSVs matched the frozen references byte for byte. Word file binary identity was not tested (document metadata may differ). The table regeneration depends on previously prepared validated inputs; it does not establish complete raw-to-report automation.

### Local GitHub-checkout table reproduction — 10 December 2026

The maintainer supplied terminal evidence of a successful run of `scripts/rebuild_tables_local.sh` using extracted analytical inputs and a dedicated macOS arm64 Python 3.13.7 virtual environment. All five direct dependencies matched `requirements-table-test.txt`; pip reported no broken requirements. The runner completed all 290 assertions, regenerated four Word table collections, and confirmed byte-for-byte identity of all 22 display CSVs against frozen references. This repeats the prior table-generation test using the GitHub checkout. Word binary equivalence was not tested. The run used frozen intermediate inputs, not a new reconstruction from raw SPSS data. See software-environment.md for the reported installed versions. Full environment export and figure-generation tests remain outstanding.

## Figure rendering and source recovery — 10 December 2026

The maintainer supplied matching local and archived checksums for the original P1 Figure 1 plotting script; the recovered 2,729-byte source matched the SHA-256 fingerprint. The two earlier P2 source checksums also match the repository manifest. The archived source was added without editing it. The approved reference artwork was inspected, and three candidate final-layout adaptations were prepared separately. P1 Figure 3 and 4 label updates were applied only to scratch copies.

In the setup environment (Python 3.13.5, Matplotlib 3.10.8 and Pillow 12.3.0), eight of nine selected figure candidates rendered from authorised archived inputs. Four (P1 Figures 2, S1 and S2; P2 Figure S1) were byte-identical PNGs and matched decoded RGB pixels. P1 Figures 3 and 4 reproduced the revised labels and appeared consistent on paired visual review; they differed at pixel level. Reconstructed P1 Figure 1 and P2 Figure 1 were rendered and visually compared; additional checks confirmed Wilson intervals and descriptive counts/proportions/differences, respectively. Final layout equivalence requires maintainer review. The P2 Figure 2 heatmap was not rendered in this environment because cmcrameri was unavailable. The original palette endpoints were confirmed against the published v1.9 lajolla source. The subsequent macOS run completed heatmap and all other figure rendering (see below). No data or figure images are distributed here.

### Local GitHub-checkout figure reproduction — 10 December 2026

The maintainer supplied terminal evidence of successful dependency installation in a separate figure virtual environment (macOS arm64; Python 3.13 ABI), with no broken requirements. The figure runner passed the 26-source integrity and adaptation checks and generated all nine selected candidates, including the previously outstanding reversed lajolla heatmap with cmcrameri 1.9. Four decoded RGB comparisons matched exactly (P1 Figures 2, S1, S2 and P2 Figure S1); five comparisons require visual and numerical review (P1 Figures 1, 3, 4; P2 Figures 1, 2). The runner checked that PNG, PDF and TIFF files existed and were non-empty; it did not verify vector or TIFF equivalence. The local report and comparison images remain in authorised storage. This record is based on maintainer-supplied terminal evidence, not independent inspection of the new local output files. All nine figures used frozen plotting inputs. The full raw-to-figure pipeline and final review of the five differing candidates remain pending.

### Review of local comparison images and frozen plotting inputs — 10 December 2026

The five non-identical paired PNGs from the maintainer's macOS run were inspected. All five left panels exactly matched the approved archived references after the same thumbnail resizing. All five right panels passed visual review for scientific content, with minor raster/layout/annotation-colour differences. Separately, the available archived numerical inputs were tested against validated reporting tables: 24 proportions and Wilson intervals (P1 Figures 1 and 3), three non-reference adjusted odds ratios and profile intervals (P1 Figure 4), 18 pooled contrasts (P2 Figure 1) and 96 clinic-stratified cells (P2 Figure 2). All checks passed. For P1 Figure 4, the final profile reference was also checked within numerical tolerance. This does not establish identity of the full-resolution PNG, PDF or TIFF files. The actual scratch input and render-script hashes from the Mac run remain to be checked using the new read-only local input audit. No original manuscript artwork or study estimates were changed.

### Local figure input audit completed — 10 December 2026

The maintainer reported a successful read-only audit of all nine actual local figure input, PNG and render-script fingerprint sets, and of the five numerical comparisons against frozen reporting tables. No files changed. This completes the frozen-input PNG scientific-content review and local provenance checks. Vector and TIFF equivalence was not independently established.

## Raw reconstruction gate — preparation

A maintained SAV-to-analytical-input entry point was prepared using the exact archived pre-model Python reconstruction block, without running the superseded regression analyses. In the setup environment, the same reconstruction block was tested on an 86-column projection of the original coded workbook export. All 168 records and 47 reconstructed columns, including missing values and original row order, matched the frozen input exactly. The original SAV and R runtime were not available for this test; actual SAV import and R export on the authorised local machine remain pending. The frozen reference is read for comparison only, not to reconstruct values. This gate does not regenerate all final tables or figures.

### Original SAV reconstruction completed — 10 December 2026

The maintainer reported successful execution of the SAV gate using foreign 0.8.91 on macOS. The coded export passed the 168-record and 84-per-group checks. All 7,896 analytical cells (168 × 47), including missingness, matched the frozen reconstructed input exactly, with identical row order. No original files were changed and no regression models fitted. This closes source-to-input verification, based on maintainer-supplied terminal evidence.

## Fresh profile refitting — preparation

A maintained Python entry point reuses the identical archived profile-likelihood fitting function (verified by AST comparison across three archived sources). It regenerates all seven final contrast families directly from reconstructed records, using explicit coding and contrast definitions rather than frozen model estimates. In the setup environment all 145 fresh Python contrasts passed the comparison to frozen Python profile estimates, including sample sizes, odds ratios, profile limits, p-values and applicable BH q-values. No paired models were fitted. This test used the available reconstructed dataset; the actual SAV-derived local run and the independent logistf comparisons on its fresh outputs remain pending. The new entry point calls the three original R validators on freshly generated contrast inputs and fails if a comparison or warning check fails. Publication table and plotting-input reconstruction are separate outstanding gates.

### Local SAV-derived profile refitting completed — 10 December 2026

The maintainer reported that all seven freshly refitted Python contrast families agreed with the frozen profile estimates (145/145) and the three original R logistf validation scripts passed all 145 comparisons with zero recorded warnings. The input fingerprint was checked against the successful original SAV reconstruction. No paired models were fitted. This establishes the source-to-fresh-profile link for the tested dataset. No participant-level data or estimates are distributed here.

## Fresh reporting table assembly — preparation

A maintained reporting-table runner generates descriptive summaries from reconstructed records, assembles reporting estimates from the freshly validated R/Python profiles, and reuses the original R source audit/bootstrap and crude GLM procedures. The archived table formatter then calculates its 290 checks and creates the 22 display CSVs and four Word collections. The integration test in the setup environment used archived reconstructed records and archived R diagnostic/model results as stand-ins because R was unavailable. With a closed-form crude log-Wald calculation, 21/22 tables matched; the remaining difference was a crude interval endpoint attributable to the original R GLM fitting convention. The maintained runner uses the original GLM function instead. With archived R crude outputs as proxies, all 290 assertions passed and all 22 display CSVs were byte-identical. This is an assembly/formatter test, not fresh R execution. The actual local bootstrap, crude GLM and fresh-profile-to-table integration remain pending. Frozen display tables are used only for comparison in the maintained runner. Figure-input generation remains a separate gate.

### Local SAV-derived reporting completed — 10 December 2026

The maintainer reported successful execution of the fresh reporting runner, including original R source audit and reliability/crude diagnostics. All 290 assertions passed, all 22 display CSVs were byte-identical and four Word collections regenerated. This establishes the SAV-to-publication-table chain through successive local gates, not yet a single-command execution.

## Fresh plotting input construction — preparation

The maintained figure-input builder derives the 13 required CSVs for nine figures from reconstructed records and reporting inputs. It compares schemas, ordered labels, flags, and numerical values against archived plotting inputs only after construction. In a preparation test using the archived reconstructed records and archived validated reporting tables as stand-ins, all 13 comparisons passed (numerical relative tolerance 1e-6, absolute tolerance 1e-12). No fresh local report workspace or fresh rendering was available in that test. The renderer now accepts an explicit fresh-input directory with no fallback to archived plotting inputs. The combined fresh local figure run remains pending.

### Local fresh figure generation completed

The maintainer reported a successful fresh-input run: 13/13 newly generated plotting CSVs agreed with archived comparison inputs and all nine candidates rendered, with input mode explicitly reported as fresh. Four decoded RGB comparisons matched the approved references; the other five did not. This establishes the successive SAV-derived computational chain through the figure rendering gate. Direct comparison of fresh and previously reviewed candidates and a single-command execution remain to be completed. No vector/TIFF identity or additional visual acceptance is inferred from the terminal transcript.

## Integrated runner preparation — 11 December 2026

A maintained master entry point orchestrates the four already validated gates in new subdirectories, preflights the installed direct dependencies and recorded R versions, captures actual local environment inventories, checks the reconstruction lineage and final counts, and compares candidate PNGs with the previously reviewed figure run. Python syntax checks and synthetic stub-based orchestration tests passed, including a deliberate failed profile stage which stopped downstream execution. No real R or original SAV was used in these synthetic orchestration tests. The actual single-command local execution is pending. See integrated-pipeline.md.

## Integrated local execution — 11 December 2026

The maintainer supplied a terminal transcript from the clean macOS checkout of commit [2e6d16f6cebc5838cf993314559ce622cf09a94d](https://github.com/bnetoketim/Childhood_Trauma_Nigeria/commit/2e6d16f6cebc5838cf993314559ce622cf09a94d). Both environment dependency checks, the 26-source integrity check and tracked-file policy passed. The master invocation completed all four computational stages and the final candidate comparison.

| Check | Result |
| --- | --- |
| Reconstruction | 168 records × 47 variables; exact values and missingness, identical row order |
| Fresh Python contrast comparisons | 145/145 |
| Independent R logistf comparisons | 145/145; zero recorded warnings |
| Publication table assertions | 290/290 |
| Publication display CSVs | 22/22 byte-identical |
| Word table collections | 4 regenerated |
| Fresh plotting CSV comparisons | 13/13 |
| Fresh figure candidates | 9/9 rendered |
| Figure provenance fingerprints | 9/9 in each of the previous and current runs |
| New versus previously reviewed candidate PNGs | 9/9 exact decoded RGB matches |

The master runner also checked original SAV identity and reconstructed-input lineage, and reported saving the private pipeline report and software inventories. The frozen reference packages were used for validation, not as substitutes for the newly calculated analytical results. No artificial paired regression was fitted. Four candidates matched approved artwork exactly in decoded RGB; five differ in layout/raster details previously reviewed for scientific content. All nine new candidates match their reviewed counterparts. No further visual review was flagged relative to those candidates. Binary Word identity and full-resolution PDF/TIFF equivalence are not claimed. The original approved artwork remains authoritative.

This milestone establishes computational reproducibility of the tested outputs on the authorised machine, with the stated reference packages and installed environments. It is based on maintainer-supplied terminal evidence, not an external replication, a fresh environment installation test or a statement that the study is free of scientific limitations. The complete private run is retained locally; no clinical data, generated tables or figure images were added to GitHub.

## Source integrity

The initial 34-file source import was verified by comparing Git blob hashes with the original local package. All 34 matched. The 25 recovered R/Python scripts were independently checked against the SHA-256 provenance manifest; all Python sources passed syntax parsing. R execution was not repeated in the repository setup environment because R was unavailable.

## Outstanding

Review of the captured environment inventories and version specifications; independent environment recreation/hash locking, optional legacy wrapper compatibility testing, author queries, manuscript consistency and study-team release approval. The validated integrated analysis requires no additional rerun for documentation-only changes. No restricted participant data or result tables are included here.
