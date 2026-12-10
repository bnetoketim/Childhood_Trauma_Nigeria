#!/usr/bin/env python3
"""Read-only audit of the nine-figure run and five nonidentical figure inputs.
Checks frozen validated aggregates, not a fresh raw-data analysis or PDF/TIFF equivalence.
"""
import argparse
import io
import json
from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportion_confint
from reproduce_figures_local import SPECS, STAGE, input_bytes, sha


def require(condition, message):
    if not condition:
        raise ValueError(message)


def frozen(project, member):
    return pd.read_csv(io.BytesIO(input_bytes(project, STAGE,
        'Okeke_Stage6_Validated_Reporting.zip',
        'Okeke_Stage6_Validated_Reporting', member)))


def same_table(a, b, keys, columns):
    a = a[keys + columns].sort_values(keys).reset_index(drop=True)
    b = b[keys + columns].sort_values(keys).reset_index(drop=True)
    pd.testing.assert_frame_equal(a, b, check_exact=False, rtol=1e-9, atol=1e-12)


def verify_numeric(project, run):
    def read(key, file):
        return pd.read_csv(run / key / file)
    for key, member, name, axis in [
        ('P1_Fig1', 'P1_T2_domain_summary.csv', 'validated_domain_summary.csv', 'domain'),
        ('P1_Fig3', 'P1_T4_burden_counts.csv', 'validated_burden_counts.csv', 'burden')]:
        d = read(key, name)
        ref = frozen(project, 'Paper1/tables/' + member)
        require(len(d) == 12 and d.N.eq(84).all(), key + ': unexpected rows or denominators')
        same_table(d, ref, ['case', axis], ['n', 'N', 'proportion', 'low95', 'high95'])
        lo, hi = proportion_confint(d.n, d.N, method='wilson')
        np.testing.assert_allclose(d.proportion, d.n / d.N)
        np.testing.assert_allclose(d.low95, lo)
        np.testing.assert_allclose(d.high95, hi)
        print(key + ': 12 proportions and Wilson intervals verified')
    d = read('P1_Fig4', 'figure_data.csv')
    require(len(d) == 4 and d.reference.sum() == 1, 'P1_Fig4: unexpected categories')
    zero = d[d.reference].iloc[0]
    require(str(zero.burden_category) == '0' and zero.category_n == 24 and zero.adjusted_OR == 1,
            'P1_Fig4: reference category differs')
    d = d[~d.reference]
    ref = frozen(project, 'Paper1/tables/P1_T4_burden_models.csv').rename(columns={
        'OR': 'adjusted_OR', 'low95': 'lower95', 'high95': 'upper95'})
    same_table(d, ref, ['burden_category'], ['category_n','adjusted_OR','lower95','upper95','p'])
    final = pd.read_csv(io.BytesIO(input_bytes(project, 'R_analysis/Okeke_Stage7_PreFreeze',
        'Okeke_Stage7_PreFreeze.zip','Okeke_Stage7_PreFreeze','QC/P1_profile_reference.csv')))
    for category in ['1', '2–3', '4–5']:
        row = d[d.burden_category.astype(str).eq(category)].iloc[0]
        q = final[final.contrast.eq(category + (' domain vs 0' if category == '1' else ' domains vs 0'))].iloc[0]
        np.testing.assert_allclose([row.adjusted_OR, row.lower95, row.upper95],
            [q.profile_OR, q.profile_low95, q.profile_high95], rtol=1e-6)
    print('P1_Fig4: 3 adjusted ORs and profile intervals verified; reference retained')
    ref = frozen(project, 'Paper2/tables/P2_T2_T3_factor_proportions.csv')
    ref.clinic = ref.clinic.replace({'Cases':'Psychiatric cases','Controls':'General outpatients'})
    d = read('P2_Fig1', 'validated_pooled_contrasts.csv')
    require(len(d) == 18 and d.factor.nunique() == 14, 'P2_Fig1: unexpected contrasts')
    require(not d.duplicated(['factor','reference','comparison']).any(), 'P2_Fig1: duplicate contrasts')
    for r in d.itertuples():
        for cat, n, N, v in [(r.reference,r.ref_met,r.ref_N,r.ref_percent),
                              (r.comparison,r.comp_met,r.comp_N,r.comp_percent)]:
            q = ref[(ref.factor == r.factor) & (ref.category == cat) & (ref.clinic == 'Pooled')]
            require(len(q) == 1 and q.met.iloc[0] == n and q.N.iloc[0] == N,
                    'P2_Fig1: pooled counts differ')
            np.testing.assert_allclose(v, 100*n/N)
        np.testing.assert_allclose(r.difference_pp, r.comp_percent-r.ref_percent)
    print('P2_Fig1: 18 pooled contrasts verified')
    d = read('P2_Fig2', 'validated_clinic_proportions.csv')
    require(len(d) == 96 and d.clinic.value_counts().eq(32).all(), 'P2_Fig2: unexpected cells')
    same_table(d, ref, ['factor','category','clinic'], ['category_code','met','N','below','proportion','low95','high95'])
    np.testing.assert_allclose(d.percent, 100*d.met/d.N)
    require(d.small_N.eq(d.N < 10).all(), 'P2_Fig2: small-N flags differ')
    print('P2_Fig2: 96 cell counts, proportions and small-denominator flags verified')


def verify_integrity(run):
    report = json.loads((run/'figure_render_report.json').read_text())
    require(set(report['figures']) == set(SPECS), 'Expected complete nine-figure report')
    for key, result in report['figures'].items():
        folder = run / key
        stem = SPECS[key][6]
        for path, expected in [(folder/(stem+'.png'),result['candidate_png_sha256']),
                               (folder/'approved_reference.png',result['reference_png_sha256']),
                               (folder/'render.py',result['render_script_sha256'])]:
            require(sha(path) == expected, key + ': file fingerprint differs: ' + path.name)
        require(set(result['input_sha256']) == set(SPECS[key][4].values()), key + ': unexpected input inventory')
        for name, expected in result['input_sha256'].items():
            require(sha(folder/name) == expected, key + ': input fingerprint differs')
    print('9/9 figure input, PNG and render-script fingerprint sets verified')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', required=True, type=Path)
    parser.add_argument('--run', required=True, type=Path)
    args = parser.parse_args()
    verify_integrity(args.run)
    verify_numeric(args.project_root, args.run)
    print('All five frozen-input numerical audits passed; no files changed.')


if __name__ == '__main__':
    main()
