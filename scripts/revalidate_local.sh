#!/usr/bin/env bash
# Re-run the frozen numerical comparisons in a fresh private workspace.
# Usage: bash scripts/revalidate_local.sh INPUT_DIRECTORY NEW_PRIVATE_WORK_DIRECTORY
set -euo pipefail
umask 077
repo=$(cd "$(dirname "$0")/.." && pwd -P)
if [ "$#" -ne 2 ]; then echo "Usage: $0 ARCHIVE_DIRECTORY NEW_PRIVATE_WORK_DIRECTORY" >&2; exit 2; fi
inputs=$(cd "$1" && pwd -P)
work=$2
if [ -e "$work" ]; then echo 'Use a new, non-existing private work directory.' >&2; exit 2; fi
mkdir -m 700 "$work"; work=$(cd "$work" && pwd -P)
case "$work/" in "$repo/"*) echo 'Workspace must be outside repository' >&2; exit 2;; esac
command -v Rscript >/dev/null
Rscript -e 'stopifnot(requireNamespace("logistf", quietly=TRUE)); if(as.character(packageVersion("logistf"))!="1.26.1") stop("Use validated logistf 1.26.1")'
# Prefer an existing extracted input; otherwise use its original ZIP.
for name in Okeke_Complete_Reanalysis Okeke_Stage6_Consistency Okeke_Stage6_Addendum Okeke_Stage7_PreFreeze; do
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
cd "$work"
Rscript "$repo/code/profile_validation/06_profile_validation.R" Okeke_Complete_Reanalysis Okeke_Stage6_Consistency
Rscript "$repo/code/additional_models/07_additional_validation.R" Okeke_Complete_Reanalysis Okeke_Stage6_Consistency Okeke_Stage6_Addendum
Rscript "$repo/code/final_reporting/08_validate_final_profiles.R" Okeke_Complete_Reanalysis Okeke_Stage7_PreFreeze
Rscript -e 'a<-read.csv("Okeke_Stage6_Consistency/R_profile_validation/profile_validation_summary.csv"); b<-read.csv("Okeke_Stage6_Addendum/R_additional_validation/additional_validation_summary.csv"); c<-read.csv("Okeke_Stage7_PreFreeze/R_final_validation/summary.csv"); stopifnot(sum(a$numeric_pass)==113,sum(b$numeric_pass)==25,sum(c$numeric_pass)==7,all(a$all_pass),all(b$all_pass),all(c$all_pass),sum(a$warnings,b$warnings,c$warnings)==0); cat("145 coefficient checks passed; zero recorded warnings.\n")'
