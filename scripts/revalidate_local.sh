#!/usr/bin/env bash
# Re-run the frozen numerical comparisons in a fresh private workspace.
# Usage: bash scripts/revalidate_local.sh ARCHIVE_DIRECTORY NEW_PRIVATE_WORK_DIRECTORY
set -euo pipefail
umask 077
repo=$(cd "$(dirname "$0")/.." && pwd -P)
if [ "$#" -ne 2 ]; then echo "Usage: $0 ARCHIVE_DIRECTORY NEW_PRIVATE_WORK_DIRECTORY" >&2; exit 2; fi
archives=$(cd "$1" && pwd -P)
work=$2
if [ -e "$work" ]; then echo 'Use a new, non-existing private work directory.' >&2; exit 2; fi
mkdir -p "$work"; work=$(cd "$work" && pwd -P)
case "$work/" in "$repo/"*) echo 'Workspace must be outside repository' >&2; exit 2;; esac
command -v Rscript >/dev/null
Rscript -e 'stopifnot(requireNamespace("logistf", quietly=TRUE)); if(as.character(packageVersion("logistf"))!="1.26.1") stop("Use validated logistf 1.26.1")'
for archive in Okeke_Complete_Reanalysis.zip Okeke_Stage6_Consistency_Audit.zip Okeke_Stage6_Addendum.zip Okeke_Stage7_PreFreeze.zip; do
  test -f "$archives/$archive" || { echo "Missing archive: $archive" >&2; exit 1; }
  unzip -q "$archives/$archive" -d "$work"
done
cd "$work"
Rscript "$repo/code/profile_validation/06_profile_validation.R" Okeke_Complete_Reanalysis Okeke_Stage6_Consistency
Rscript "$repo/code/additional_models/07_additional_validation.R" Okeke_Complete_Reanalysis Okeke_Stage6_Consistency Okeke_Stage6_Addendum
Rscript "$repo/code/final_reporting/08_validate_final_profiles.R" Okeke_Complete_Reanalysis Okeke_Stage7_PreFreeze
Rscript -e 'a<-read.csv("Okeke_Stage6_Consistency/R_profile_validation/profile_validation_summary.csv"); b<-read.csv("Okeke_Stage6_Addendum/R_additional_validation/additional_validation_summary.csv"); c<-read.csv("Okeke_Stage7_PreFreeze/R_final_validation/summary.csv"); stopifnot(sum(a$numeric_pass)==113,sum(b$numeric_pass)==25,sum(c$numeric_pass)==7,all(a$all_pass),all(b$all_pass),all(c$all_pass),sum(a$warnings,b$warnings,c$warnings)==0); cat("145 coefficient checks passed; zero recorded warnings.\n")'
