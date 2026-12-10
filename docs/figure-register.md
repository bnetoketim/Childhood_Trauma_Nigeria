# Figure provenance and reproduction

All original archived scripts are preserved in code/figures/ and fingerprinted in code_manifest.csv. Selected figure adaptations are separately identified in scripts/adapt_figures.py and scripts/p2_fig1_optionE.py. The runner applies adaptations to private scratch copies only.

| Selected figure | Source / adaptation | Setup-environment test, 10 December 2026 |
|---|---|---|
| P1 Figure 1 horizontal bars | P1_Fig1_original/make_figure.py; reconstructed final title-free layout | Rendered; Wilson intervals checked, visual comparison close; review required |
| P1 Figure 2 CTQ violins | P1_Fig2/make_figure.py | PNG pixel-identical |
| P1 Figure 3 cumulative trauma burden | P1_Fig3/make_figure.py; trauma terminology adaptation | Rendered; visually consistent with revised artwork, not pixel-identical |
| P1 Figure 4 floating intervals | P1_Fig4_OptionC/make_figure.py; trauma terminology adaptation | Rendered; visually consistent with revised artwork, not pixel-identical |
| P1 Figure S1 co-occurrence | P1_FigS1/make_figure.py | PNG pixel-identical |
| P1 Figure S2 exact combinations | P1_FigS2/make_figure.py | PNG pixel-identical |
| P2 Figure 1 Option E pooled contrasts | scripts/p2_fig1_optionE.py (reconstructed from earlier source and approved artwork) | Rendered; counts, proportions and differences checked; visual comparison close; review required |
| P2 Figure 2 reversed lajolla heatmap | P2_Fig2_earlier_palette/plot_figure.py; documented colour-map adaptation | Source adapted; complete execution with cmcrameri pending |
| P2 Figure S1 profile associations | P2_FigS1_OptionE_profile/make_figure.py | PNG pixel-identical |

The maintainer reported SHA-256 agreement between the extracted and ZIP versions of the original 2,729-byte P1 Figure 1 source: 8cd3a66c695398783375b5f0ee301df24367fd108876d1473ad180603b89c6da. The recovered text was verified byte for byte against this fingerprint before import. This original polished layout is not the selected title-free layout. Both original P2 Figure 1 and Figure 2 local checksums agree with their earlier-palette repository manifest entries. The Option E artwork archive lists no original plotting code. The P2 Figure 2 reconstruction uses the genuine Crameri lajolla reversed colour map (cmcrameri 1.9 selected for testing, Scientific Colour Maps 8.0); the exact historical installed version is not established. The approved PDF endpoint colours agree with the v1.9 map. Full heatmap colour/render comparison remains required.

For P1 Figures 3 and 4, the latest manuscript artwork was revised from SVG labels; rendering directly from the adapted plotting code can produce different raster pixels without changing scientific content. Do not substitute the earlier Wald-based P2 S1 or earlier colour options.

## Local comparison

Run scripts/reproduce_figures_local.py in a dedicated figure environment. The reference for P1 is the latest V2 manuscript publication artwork. P2 references are the selected figures in the validated reporting package, including the final profile-likelihood S1 (not the earlier Option E S1). Inputs and comparison PNGs remain in a private output directory. The JSON report captures fingerprints and exact decoded RGB comparisons; pixel differences require visual and numerical review, not automatic scientific failure. A successful render does not establish independent statistical validation or raw-data-to-figure reproducibility. Review labels, marker/interval encodings, denominators and palette against approved artwork; maintain the approved source figures until any differences have been reviewed.
