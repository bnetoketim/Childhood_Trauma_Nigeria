# Fresh figure inputs and rendering

The maintained builder uses the successful SAV reconstruction and fresh reporting workspaces. It calculates the five sorted individual CTQ domain score inputs from the reconstructed records, exact combinations from the domain flags, descriptive plotting inputs from fresh reporting tables and adjusted profile plotting inputs from freshly validated model reporting. It checks the reconstructed dataset fingerprint and the successful reporting summary before constructing inputs. It then compares all 13 generated CSVs against the archived plotting inputs, checking ordered rows, schema, labels, flags and numerical agreement (relative tolerance 1e-6, absolute tolerance 1e-12; BH classifications must agree). No archived plotting values are used in construction.

Activate the separate validated figure environment and run:

    python scripts/build_figures_local.py --project-root /private/study --reconstruction /private/completed-reconstruction --reporting /private/completed-fresh-reporting --output /private/new-fresh-figure-run

The output directory must be new and outside the checkout. The builder writes the inputs under fresh_inputs and calls the existing figure renderer with --fresh-inputs. In that mode, missing fresh inputs stop execution; the renderer never falls back to frozen plotting inputs. Reference artwork is still used for image comparison. All nine figures must render in PNG, PDF and TIFF and the input fingerprints must agree with the new inputs. A fresh_figure_report.json records the input comparison results and render count. Pixel identity is diagnostic, not required for equivalent numerical content. Keep approved manuscript artwork unchanged; review any new visual differences. The output includes restricted individual-score inputs and must not be committed or shared wholesale.

Preparation test: all 13 input comparisons passed using archived reconstructed records and archived validated reporting tables as stand-ins. The modified render mode and actual fresh local run have not yet been executed. The earlier nine-figure macOS rendering and visual review used frozen inputs. Single-command consolidation and complete environment specification remain outstanding.

## Local fresh figure generation completed

The maintainer supplied terminal evidence of successful local generation of all 13 new plotting inputs and all nine figures from the verified SAV reconstruction and fresh reporting results. All 13 comparisons passed. Four decoded PNGs matched the approved artwork exactly (P1 Figures 2, S1, S2 and P2 Figure S1), the same four as in the frozen-input run. The other five rendered successfully with raster differences. Matching comparison statuses do not by themselves establish that the new candidates match the previously reviewed candidates. The integrated runner performs a direct decoded RGB comparison with that prior run. Approved artwork remains unchanged.

## Integrated candidate comparison — 11 December 2026

All nine freshly rendered PNGs exactly matched the previously reviewed candidates in decoded RGB pixels during the successful master execution. Both runs passed all nine fingerprint sets. Four candidates matched approved artwork exactly, while the other five retain the previously reviewed, scientifically acceptable graphical differences. No additional visual review was flagged relative to the reviewed candidates. No approved artwork was replaced; PDF/TIFF equivalence is not claimed.
