# Figure provenance and remaining source recovery

| Figure | Source code in repository | Status |
|---|---|---|
| P1 Fig 1 horizontal prevalence bars | historical_base/02_figures.py is earlier design | Exact final recreation script not recovered |
| P1 Fig 2 CTQ violins | figures/P1_Fig2 | recovered; local individual-score input required |
| P1 Fig 3 burden distribution | figures/P1_Fig3 | recovered |
| P1 Fig 4 floating CIs | figures/P1_Fig4_OptionC | recovered |
| P1 Fig S1 co-occurrence | figures/P1_FigS1 | recovered |
| P1 Fig S2 exact combinations | figures/P1_FigS2 | recovered |
| P2 Fig 1 pooled contrasts | figures/P2_Fig1_earlier_palette | earlier palette script recovered, final Option E source not confirmed |
| P2 Fig 2 clinic heatmap | figures/P2_Fig2_earlier_palette | earlier palette script recovered, final reversed lajolla source not confirmed |
| P2 Fig S1 profile associations | figures/P2_FigS1_OptionE_profile | recovered from validated reporting archive |

Original figure scripts expect CSVs adjacent to the scripts (or a local Prism directory for P1 Fig 2). Run copies in a local private scratch directory, never inside this repository. Final artwork is held in the Stage 6 validated reporting archive. Do not substitute earlier colour options. Before release, recover the three exact missing final plot scripts and regenerate and compare all nine figures against the selected artwork; no image data or intermediate CSVs are shipped in this code-only kit.
