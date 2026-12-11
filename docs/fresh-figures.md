# Figure input construction and rendering

The figure builder derives 13 plotting CSVs from reconstructed records and fresh reporting inputs. These include the five sorted CTQ domain-score files, descriptive aggregates, exact combinations and profile-likelihood model estimates.

The script checks data lineage and reporting validation before comparing generated inputs with archived reference inputs. It verifies ordered rows, schemas, labels, flags, missingness and numerical agreement (relative tolerance 1e-6, absolute tolerance 1e-12); BH significance classifications must agree. The renderer's explicit fresh-input mode does not fall back to archived plotting data.

## Execution

Use the figure environment:

```bash
python scripts/build_figures_local.py --project-root /path/to/authorised-study --reconstruction /path/to/reconstruction --reporting /path/to/reporting --output /path/to/new-figures
```

The output contains the fresh inputs, rendered PNG/PDF/TIFF files, comparison images and fingerprint reports. Reference artwork is used for comparison only. Keep all inputs and generated files outside the repository, particularly individual-score data.

## Validation

The integrated run passed all 13 input comparisons and rendered nine figures. All nine decoded candidate PNGs matched the previously reviewed candidates exactly. Four are pixel-identical to the approved artwork; five retain previously reviewed layout/raster differences without identified scientific-content discrepancies. See [figure provenance](figure-register.md).
