#!/usr/bin/env python3
"""Private, read-only source-to-reconstructed-input gate; no regression models fitted."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[1]
SOURCE = REPO / 'code/historical_base/01_reanalyse.py'
BOUNDARY = "D.to_csv(V/'analysis_input_reconstructed.csv',index=False)"


def reconstruct(codes, output):
    """Execute exactly the pre-model reconstruction block of archived Python source."""
    source = SOURCE.read_text(encoding='utf-8')
    if source.count(BOUNDARY) != 1:
        raise RuntimeError('Archived reconstruction boundary changed')
    prefix = source.split(BOUNDARY, 1)[0] + BOUNDARY + '\n'
    # Record original CTQ audit and deterministic reliability diagnostics as well.
    prefix += "pd.DataFrame(audit,columns=['domain','n','stored_score_mismatches','stored_flag_mismatches','stored_severity_mismatches']).to_csv(V/'source_ctq_audit.csv',index=False)\n"
    prefix += "pd.DataFrame(rel,columns=['domain','clinic','n','alpha','bootstrap_low','bootstrap_high']).to_csv(V/'source_reliability.csv',index=False)\n"
    subprocess.run([sys.executable, '-c', prefix, str(codes), str(output)], check=True)
    return output / 'validation/analysis_input_reconstructed.csv'


def compare(actual, reference):
    import numpy as np
    import pandas as pd
    a, b = pd.read_csv(actual), pd.read_csv(reference)
    keys = ['pair','case']  # record linkage only, not individual recruitment matching
    if list(a.columns) != list(b.columns) or a.shape != b.shape:
        raise RuntimeError('Reconstructed schema or dimensions differ')
    if len(a)!=168 or a.duplicated(keys).any() or b.duplicated(keys).any():
        raise RuntimeError('Unexpected record linkage')
    order_same = a[keys].equals(b[keys])
    a, b = [x.sort_values(keys).reset_index(drop=True) for x in (a,b)]
    if not a[keys].equals(b[keys]):
        raise RuntimeError('Record keys differ')
    # Every reconstructed column is numeric; compare exact values and missingness.
    bad = {k:int((~np.isclose(a[k].to_numpy(float),b[k].to_numpy(float),rtol=0,atol=0,equal_nan=True)).sum()) for k in a.columns}
    bad = {k:v for k,v in bad.items() if v}
    return {'records':len(a),'columns':len(a.columns),'row_order_identical':order_same,'mismatched_cells_by_column':bad,'pass':not bad}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sav',required=True,type=Path)
    p.add_argument('--reference',required=True,type=Path,help='Frozen reconstructed input; comparison only')
    p.add_argument('--output',required=True,type=Path)
    args=p.parse_args(); sav,ref,out=(x.resolve() for x in (args.sav,args.reference,args.output))
    if out==REPO or REPO in out.parents or out.exists(): p.error('Use a new private workspace outside the checkout')
    if not sav.is_file() or not ref.is_file(): p.error('Missing SAV or frozen reference')
    subprocess.run([sys.executable,str(REPO/'scripts/check_code.py')],check=True)
    import pandas, numpy, scipy, statsmodels
    subprocess.run(['Rscript','-e',"stopifnot(requireNamespace('foreign',quietly=TRUE))"],check=True)
    os.umask(0o077); out.mkdir(mode=0o700)
    # Temporary coded export is deleted automatically; derived records remain private.
    with tempfile.TemporaryDirectory(prefix='coded_',dir=out) as tmp:
        codes=Path(tmp)/'coded.csv'
        subprocess.run(['Rscript',str(REPO/'scripts/export_sav_codes.R'),str(sav),str(codes)],check=True)
        rebuilt=reconstruct(codes,out)
    result=compare(rebuilt,ref)
    result.update({'source_sha256':sha(sav),'reference_sha256':sha(ref),'reconstructed_sha256':sha(rebuilt),'archived_source_sha256':sha(SOURCE),'python':sys.version.split()[0]})
    (out/'reconstruction_report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f"{result['records']} records; {result['columns']} reconstructed columns compared; same row order: {result['row_order_identical']}")
    if not result['pass']:
        print('Mismatch counts by column:',result['mismatched_cells_by_column']); raise SystemExit('STOP: source reconstruction differs from frozen input; do not proceed')
    print('All reconstructed values and missingness agree exactly after record-key alignment.')
    print('Source-to-input gate passed. No regression models fitted; no original files changed.')


if __name__=='__main__': main()
