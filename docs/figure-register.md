# Figure provenance and reproducibility

The plotting sources are identified in the [source manifest](../code_manifest.csv). Layout and terminology adaptations are implemented in `scripts/adapt_figures.py` and `scripts/p2_fig1_optionE.py`; they do not change the numerical inputs.

| Figure | Plotting source or adaptation | Comparison with approved PNG |
| --- | --- | --- |
| P1 Figure 1: domain proportions | P1_Fig1_original; reconstructed title-free grouped bars | Scientifically consistent; layout differences |
| P1 Figure 2: domain scores | P1_Fig2 | Exact decoded RGB match |
| P1 Figure 3: domain burden | P1_Fig3; revised terminology | Scientifically consistent; raster differences |
| P1 Figure 4: adjusted burden associations | P1_Fig4_OptionC; revised terminology | Scientifically consistent; raster differences |
| P1 Figure S1: domain co-occurrence | P1_FigS1 | Exact decoded RGB match |
| P1 Figure S2: exact combinations | P1_FigS2 | Exact decoded RGB match |
| P2 Figure 1: pooled descriptive contrasts | scripts/p2_fig1_optionE.py; reconstructed layout | Scientifically consistent; layout differences |
| P2 Figure 2: clinic-stratified proportions | P2_Fig2_earlier_palette; reversed lajolla adaptation | Scientifically consistent; annotation colour differences |
| P2 Figure S1: domain associations | P2_FigS1_OptionE_profile | Exact decoded RGB match |

P1 uses navy and wine-red encodings; P2 uses teal (#018571), burnt orange (#D55E00) and the reversed Crameri lajolla colour map (cmcrameri 1.9). P2 Figure S1 uses profile-likelihood confidence intervals and BH significance markers; the earlier Wald figure is not the final specification.

The selected title-free P1 Figure 1, P2 Figure 1 layout and P2 Figure 2 colour map were reconstructed from archived sources and approved artwork. P1 Figures 3 and 4 include terminology adaptations. The earlier plotting sources and their archive provenance are preserved in the manifest and the validated source history.

## Numerical and image verification

The archived aggregates were checked for 24 proportions and Wilson intervals (P1 Figures 1 and 3), three adjusted odds ratios and profile intervals (P1 Figure 4), 18 pooled contrasts (P2 Figure 1), and 96 clinic-stratified cells (P2 Figure 2). All checks passed. The corresponding comparison images were reviewed for scientific content. The local audit also verified all nine input, PNG and rendering-script fingerprint sets.

In the integrated execution on 11 December 2026, all nine freshly calculated candidate PNGs matched the previously reviewed candidates in decoded RGB pixels; both sets of nine fingerprints were verified. No additional differences were flagged. PNG comparisons do not establish binary or full-resolution PDF/TIFF equivalence. Approved manuscript artwork remains authoritative.

## Reference locations

The renderer locates reference inputs in the authorised project directory or the corresponding archive files. P1 approved artwork is read from the manuscript V2 figure package; P2 artwork is read from the validated reporting package. Exact file mappings are defined in `SPECS` in `scripts/reproduce_figures_local.py`. These internal storage names are required for execution and are not distributed study files.
