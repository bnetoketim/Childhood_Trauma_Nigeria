# Figure provenance and remaining source recovery

| Figure | Source code in repository | Status |
|---|---|---|
| P1 Fig 1 horizontal prevalence bars | historical_base/02_figures.py is earlier design | Original polished script located in maintainer's local archive; content and agreement with final recreated artwork not yet verified |
| P1 Fig 2 CTQ violins | figures/P1_Fig2 | recovered; local individual-score input required |
| P1 Fig 3 burden distribution | figures/P1_Fig3 | recovered |
| P1 Fig 4 floating CIs | figures/P1_Fig4_OptionC | recovered |
| P1 Fig S1 co-occurrence | figures/P1_FigS1 | recovered |
| P1 Fig S2 exact combinations | figures/P1_FigS2 | recovered |
| P2 Fig 1 pooled contrasts | figures/P2_Fig1_earlier_palette | Earlier palette script located locally and already archived here; final Option E archive lists no Python/R source |
| P2 Fig 2 clinic heatmap | figures/P2_Fig2_earlier_palette | Earlier palette script located locally and already archived here; final reversed lajolla source not confirmed |
| P2 Fig S1 profile associations | figures/P2_FigS1_OptionE_profile | recovered from validated reporting archive |

Original figure scripts expect CSVs adjacent to the scripts (or a local Prism directory for P1 Fig 2). Run copies in a local private scratch directory, never inside this repository. Final artwork is held in the Stage 6 validated reporting archive. Do not substitute earlier colour options. Before release, recover or reconstruct the three outstanding final plot scripts and regenerate and compare all nine figures against the selected artwork; no image data or intermediate CSVs are shipped in this code-only kit.

## Local source inventory — 10 December 2026

The maintainer's local inventory located the original 2,729-byte P1 Figure 1 `make_figure.py` in both the polished figure directory and the corresponding ZIP. Its source has not yet been imported or compared with the approved horizontal-bar artwork. P2 Figure 1 and Figure 2 original archive scripts have sizes of 3,579 and 4,552 bytes, consistent with the earlier-palette scripts in this repository; byte identity remains to be checked locally. No Python, R, Rmd or shell source was listed in the Option E artwork ZIP. The recovered P2 Figure S1 profile source must not be replaced by the earlier Wald plotting script. The selected P1 Figures 3 and 4 require verification against the trauma-labelled manuscript revision. Preserve original source fingerprints and distinguish recovered code from adaptations; no final rendering equivalence is claimed until all nine figures have been compared.
