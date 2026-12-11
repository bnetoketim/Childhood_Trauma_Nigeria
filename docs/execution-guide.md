# Execution guide

For the scientific rationale, measurement rules and model specifications, see [statistical analysis](../statistical_analysis/README.md).

## Requirements

Use an authorised local machine. Keep all data, references and generated files outside the Git checkout. Every analysis must write to a new private directory. Refer to the [software environment](software-environment.md) for validated versions and package inventories.

## Environment setup

Use Python 3.13.7 and two separate virtual environments outside the checkout. The full installed Python inventories are version-pinned but not hash-locked.

```bash
python3 -m venv /path/to/table-env
/path/to/table-env/bin/python -m pip install -r requirements-table-macos-lock.txt
/path/to/table-env/bin/python -m pip check

python3 -m venv /path/to/figure-env
/path/to/figure-env/bin/python -m pip install -r requirements-figures-macos-lock.txt
/path/to/figure-env/bin/python -m pip check
```

Install R 4.6.1 and the required packages, including foreign 0.8-91 and logistf 1.26.1. The recorded R dependency inventory is [requirements-r-macos.txt](../requirements-r-macos.txt). It is a version specification, not an automated package installer.

## Static checks

These checks do not access research data.

```bash
python3 scripts/check_code.py
python3 scripts/check_tracked_files.py
bash -n scripts/revalidate_local.sh
bash -n scripts/rebuild_tables_local.sh
```

## Integrated analysis

Use the [integrated pipeline](integrated-pipeline.md) for the complete SAV-to-publication workflow. Individual steps are documented for targeted verification:

| Step | Guide |
| --- | --- |
| Source data reconstruction | [SPSS reconstruction](raw-reconstruction.md) |
| Profile-likelihood modelling and R validation | [Statistical refitting](profile-refitting.md) |
| Publication reporting | [Table generation](fresh-reporting.md) |
| Plotting input calculation and rendering | [Figure generation](fresh-figures.md) |
| Figure comparisons and provenance | [Figure register](figure-register.md) |

## Reference-based verification

For numerical comparison using existing restricted analytical inputs, the following packages or corresponding extracted directories are required:

- `Okeke_Complete_Reanalysis.zip`
- `Okeke_Stage6_Consistency_Audit.zip` (extracted directory: `Okeke_Stage6_Consistency`)
- `Okeke_Stage6_Addendum.zip`
- `Okeke_Stage7_PreFreeze.zip`

```bash
bash scripts/revalidate_local.sh /path/to/inputs /path/to/new-validation
```

The independent R scripts passed within the integrated workflow; this alternative archive/extracted-directory wrapper has not been separately retested in its revised form.

To regenerate tables from existing validated reporting inputs, use the table environment and the base, `Okeke_Stage6_Validated_Reporting` and final comparison packages:

```bash
bash scripts/rebuild_tables_local.sh /path/to/inputs /path/to/new-tables
```

This reference-based route reproduced all 22 display CSVs and 290 assertions. The primary integrated route instead regenerates the reporting inputs from the original SAV.

For reference-based figure rendering, use the figure environment:

```bash
python scripts/reproduce_figures_local.py --project-root /path/to/authorised-study --output /path/to/new-figures
python scripts/verify_figure_inputs_local.py --project-root /path/to/authorised-study --run /path/to/new-figures
```

All outputs remain restricted. Historical standalone analyses under `code/historical_base/` include superseded models and must not be used as the final reporting workflow.
