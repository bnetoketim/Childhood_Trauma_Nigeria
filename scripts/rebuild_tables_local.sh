#!/usr/bin/env bash
# Regenerate publication tables from frozen validated inputs, not original raw data.
set -euo pipefail
umask 077
repo=$(cd "$(dirname "$0")/.." && pwd -P)
if [ "$#" -ne 2 ]; then echo "Usage: $0 INPUT_DIRECTORY NEW_PRIVATE_WORK_DIRECTORY" >&2; exit 2; fi
inputs=$(cd "$1" && pwd -P)
work=$2
if [ -e "$work" ]; then echo "Use a new, non-existing private work directory." >&2; exit 2; fi
# Check the selected interpreter before creating or copying private inputs.
if ! python3 -c 'import numpy, pandas; from scipy.stats import norm; from statsmodels.stats.multitest import multipletests; from docx import Document' ; then
  echo "Python dependencies unavailable in the active interpreter." >&2
  echo "Activate a dedicated virtual environment and install requirements-table-test.txt (see docs/execution-guide.md)." >&2
  exit 1
fi
mkdir -m 700 "$work"
work=$(cd "$work" && pwd -P)
case "$work/" in "$repo/"*) echo "Workspace must be outside repository" >&2; exit 2;; esac
# Prefer an existing extracted input; otherwise use its original ZIP.
for name in Okeke_Complete_Reanalysis Okeke_Stage6_Validated_Reporting Okeke_Stage7_PreFreeze; do
  archive="$name.zip"
  if [ "$name" = Okeke_Stage6_Consistency ]; then archive=Okeke_Stage6_Consistency_Audit.zip; fi
  if [ -d "$inputs/$name" ]; then
    printf 'Copying extracted input: %s\n' "$name"
    cp -R "$inputs/$name" "$work/"
  elif [ -f "$inputs/$archive" ]; then
    printf 'Extracting archive: %s\n' "$archive"
    unzip -q "$inputs/$archive" -d "$work"
  else
    echo "Missing input: $name or $archive in $inputs" >&2
    exit 1
  fi
  test -d "$work/$name" || { echo "Unexpected archive layout: $name" >&2; exit 1; }
done
mkdir -p "$work/rebuilt/QC" "$work/rebuilt/Paper1" "$work/rebuilt/Paper2"
cp "$work/Okeke_Stage7_PreFreeze/QC/P1_profile_reference.csv" "$work/rebuilt/QC/"
python3 "$repo/code/final_reporting/09_prepare_tables.py" "$work/Okeke_Stage6_Validated_Reporting" "$work/Okeke_Complete_Reanalysis" "$work/rebuilt"
python3 - "$work" <<'PY'
from pathlib import Path
import sys
import pandas as pd
p = Path(sys.argv[1])
a, b = p / "rebuilt", p / "Okeke_Stage7_PreFreeze"
files = sorted(a.glob("Paper*/*.csv"))
expected = sorted(b.glob("Paper*/*.csv"))
assert len(files) == 22 and len(expected) == 22, "Unexpected number of tables"
assert {f.relative_to(a) for f in files} == {f.relative_to(b) for f in expected}, "Table paths differ"
for f in files:
    assert f.read_bytes() == (b / f.relative_to(a)).read_bytes(), f"Table differs: {f.name}"
checks = pd.read_csv(a / "QC/Stage7_checks.csv")
assert len(checks) == 290 and checks["pass"].eq(True).all(), "Table audit failed"
print("290 assertions passed; 22 display CSVs byte-identical to frozen references.")
PY
