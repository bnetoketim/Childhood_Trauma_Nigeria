# Software environment

The integrated validation of 11 December 2026 used two separate Python virtual environments and an R installation on macOS arm64.

| Component | Recorded version |
| --- | --- |
| Platform | macOS 27.2.1, arm64 |
| Python (both environments) | 3.13.7, Clang 17.0.0 |
| R | 4.6.1 |
| foreign | 0.8-91 |
| logistf | 1.26.1 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| SciPy | 1.17.0 |
| statsmodels | 0.14.6 |
| python-docx (tables) | 1.2.0 |
| Matplotlib (figures) | 3.10.8 |
| Pillow (figures) | 12.3.0 |
| cmcrameri (figures) | 1.9 |

## Dependency specifications

| File | Scope |
| --- | --- |
| [requirements-table-test.txt](../requirements-table-test.txt) | Direct table dependencies checked by the master runner |
| [requirements-figures.txt](../requirements-figures.txt) | Direct figure dependencies checked by the master runner |
| [requirements-table-macos-lock.txt](../requirements-table-macos-lock.txt) | Complete installed table-environment version inventory captured during the integrated run |
| [requirements-figures-macos-lock.txt](../requirements-figures-macos-lock.txt) | Complete installed figure-environment version inventory captured during the integrated run |
| [requirements-r-macos.txt](../requirements-r-macos.txt) | Installed versions of foreign, logistf and recursive required dependencies reported on the validated machine |

The Python inventories reproduce the reported `pip freeze --all` output. The R inventory was obtained from installed package metadata using recursive Depends, Imports and LinkingTo dependencies, including base and recommended packages. It was queried after the integrated run; it is not a separate package-installation test.

See the [execution guide](execution-guide.md) for environment setup. These version inventories are not hash-locked distributions or cross-platform environment specifications. Recreating the environments on another machine requires validation. Each integrated run captures package inventories, runtime/platform information and the exact checkout commit in restricted local storage.
