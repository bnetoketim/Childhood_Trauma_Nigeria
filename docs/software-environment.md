# Software environment

| Component | Recorded version | Scope |
| --- | --- | --- |
| R | 4.6.1 | Independent statistical validation |
| logistf | 1.26.1 | Penalised profile-likelihood inference |
| Python | 3.13.5 | Original Python calculations and table regeneration |
| pandas | 2.2.3 | Original calculations and table regeneration |
| SciPy | 1.17.0 | Original calculations and table regeneration |
| statsmodels | 0.14.6 | Original calculations and table regeneration |
| NumPy | 2.3.5 | Table regeneration environment, 9 December 2026 |
| python-docx | 1.2.0 | Table regeneration environment, 9 December 2026 |
| Matplotlib | 3.10.8 | Available in table regeneration environment, not verified as original figure runtime |
| Pillow | 12.3.0 | Available in table regeneration environment, not verified as original figure runtime |
| GraphPad Prism | 11.2.0 (337) | Local graphical exploration |

## Reported macOS table reproduction environment — 10 December 2026

Python 3.13.7 (arm64 macOS); direct dependencies verified against requirements-table-test.txt. The installation transcript additionally records the following package versions (not a complete independently captured `pip freeze` inventory):

| Package | Installed version |
| --- | --- |
| lxml | 6.2.1 |
| packaging | 26.4 |
| patsy | 1.0.3 |
| python-dateutil | 4.0.0 |
| pytz | 2026.6 |
| typing_extensions | 4.16.0 |
| tzdata | 2026.6 |

The reported `pip check` found no broken requirements, and all table checks passed. Preserve the actual full environment export before installing additional figure dependencies. These observations do not establish a cross-platform dependency lock.

Exact R package inventories remain in the archived session records. Original figure dependency versions and full transitive environment locks have not been established. No claim of an identical environment on arbitrary operating systems is made.

Recommended practice: preserve sessionInfo(), pip freeze, platform, and commit hash with each authorised rerun. Do not store private directory names or clinical results in public logs.

On 10 December 2026, the maintainer confirmed creation of local Python package/version, R session/package and Git commit inventories outside the Git checkout before figure dependency installation. The maintainer subsequently supplied the complete Python pip freeze --all output; it is preserved verbatim (apart from an explanatory comment) in requirements-table-macos-lock.txt. The R inventory contents have not yet been audited. No private paths or participant records are included in the repository.

The figure candidate environment is separate (requirements-figures.txt). Direct versions: NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, statsmodels 0.14.6, Matplotlib 3.10.8 and Pillow 12.3.0; cmcrameri 1.9 was used for the successful macOS heatmap test (see https://pypi.org/project/cmcrameri/1.9/). These are test targets, not a claim of complete historical environment identity. Capture the full figure environment after macOS testing.

## Successful macOS figure environment — 10 December 2026

The installation transcript records all seven direct dependencies matching requirements-figures.txt and pip 26.3.1. Additional installed packages reported: contourpy 1.4.0, cycler 0.12.1, fonttools 4.69.1, kiwisolver 1.5.1, packaging 26.4, patsy 1.0.3, pyparsing 3.3.3, python-dateutil 4.0.0, pytz 2026.6 and tzdata 2026.6. The installation reported no broken requirements; all nine figure candidates rendered. This is an installation-transcript inventory rather than a verified full pip freeze. Preserve the actual environment export, Python version and commit locally before any further dependency changes. Final visual/numerical review and a complete R environment specification remain pending.

The original SAV reconstruction passed on macOS using R foreign 0.8.91 (maintainer-supplied terminal evidence). The fresh profile refitting runner requires the already validated table environment and logistf 1.26.1; no additional Python dependencies are needed.

The master pipeline records `pip freeze --all`, Python and platform information for both environments, the R session and installed package inventory, and the checkout commit under the private run directory. The runner preflights direct Python dependency versions and R 4.6.1, foreign 0.8.91 and logistf 1.26.1. These captures are environment inventories, not complete hash-locked or independently recreated environments.

## Integrated execution environment — 11 December 2026

The maintainer reported a successful integrated run at commit `2e6d16f6cebc5838cf993314559ce622cf09a94d`, including successful checks of both Python environments and the required R, foreign and logistf versions. Actual environment inventories and the commit were saved in the private run. Their full contents have not yet been inspected here. Use these captured inventories for the final version specifications, keeping private paths and any sensitive information out of the repository. A version inventory is not a hash-locked installation or evidence of independently recreating the complete environment.
