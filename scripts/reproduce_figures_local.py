#!/usr/bin/env python3
"""Regenerate selected figure candidates from authorised local inputs; never upload data.

Archived source scripts are copied to a new private workspace, and documented
layout adaptations are applied only to scratch copies. This is a rendering
workflow using frozen figure inputs by default, or explicitly supplied fresh inputs.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile
import importlib.metadata as metadata
from adapt_figures import p1_fig1, p1_trauma_labels, p2_fig2

REPO = Path(__file__).resolve().parents[1]
STAGE = 'R_analysis/Okeke_Stage6_Validated_Reporting'
P1REF = 'Manuscript_1/Okeke_BJPsych_Open_Complete_Manuscript_V2/Publication_Figures'
P2REF = STAGE + '/Paper2/figures'
ARCH = 'Archive/Archive'
# (input folder, archive filename, archive root, required input file paths)
SPECS = {
    'P1_Fig1': ('P1_Fig1_original/make_figure.py', STAGE, 'Okeke_Stage6_Validated_Reporting.zip', 'Okeke_Stage6_Validated_Reporting', {'Paper1/tables/P1_T2_domain_summary.csv':'validated_domain_summary.csv'}, p1_fig1, 'P1_Fig1_horizontal_bars_recreated', P1REF+'/Figure_1_horizontal_bars_recreated.png'),
    'P1_Fig2': ('P1_Fig2/make_figure.py', 'Prism_analysis/Okeke_P1_Fig2_Polished', 'Okeke_P1_Fig2_Polished.zip', 'Okeke_P1_Fig2_Polished', {f'score_data/P1_{k}_individual_scores.csv':f'score_data/P1_{k}_individual_scores.csv' for k in ('PA','EA','SA','PN','EN')}, None, 'P1_Fig2_CTQ_domain_violins', P1REF+'/Figure_2_CTQ_domain_violins.png'),
    'P1_Fig3': ('P1_Fig3/make_figure.py', 'Prism_analysis/Okeke_P1_Fig3_Polished', 'Okeke_P1_Fig3_Polished.zip', 'Okeke_P1_Fig3_Polished', {'validated_burden_counts.csv':'validated_burden_counts.csv'}, p1_trauma_labels, 'P1_Fig3_burden_distribution', P1REF+'/Figure_3_burden_distribution.png'),
    'P1_Fig4': ('P1_Fig4_OptionC/make_figure.py', 'Prism_analysis/Okeke_P1_Fig4_OptionC', 'Okeke_P1_Fig4_OptionC_Complete.zip', 'Okeke_P1_Fig4_OptionC', {'figure_data.csv':'figure_data.csv'}, p1_trauma_labels, 'P1_Fig4_floating_confidence_intervals', P1REF+'/Figure_4_floating_confidence_intervals.png'),
    'P1_FigS1': ('P1_FigS1/make_figure.py', 'Prism_analysis/Okeke_P1_FigS1_Polished', 'Okeke_P1_FigS1_Polished.zip', 'Okeke_P1_FigS1_Polished', {'cooccurrence_counts_and_percent.csv':'cooccurrence_counts_and_percent.csv'}, None, 'P1_FigS1_domain_cooccurrence', P1REF+'/Figure_S1_domain_cooccurrence.png'),
    'P1_FigS2': ('P1_FigS2/make_figure.py', 'Prism_analysis/Okeke_P1_FigS2_Polished', 'Okeke_P1_FigS2_Polished.zip', 'Okeke_P1_FigS2_Polished', {'exact_combinations.csv':'exact_combinations.csv'}, None, 'P1_FigS2_exact_combinations', P1REF+'/Figure_S2_exact_combinations.png'),
    'P2_Fig1': (None, ARCH+'/Okeke_P2_Fig1_Polished', 'Okeke_P2_Fig1_Polished.zip', 'Okeke_P2_Fig1_Polished', {'validated_pooled_contrasts.csv':'validated_pooled_contrasts.csv'}, None, 'P2_Fig1_pooled_descriptive_contrasts_optionE', P2REF+'/P2_Fig1_pooled_descriptive_contrasts_optionE.png'),
    'P2_Fig2': ('P2_Fig2_earlier_palette/plot_figure.py', ARCH+'/Okeke_P2_Fig2_Polished', 'Okeke_P2_Fig2_Polished.zip', 'Okeke_P2_Fig2_Polished', {'validated_clinic_proportions.csv':'validated_clinic_proportions.csv'}, p2_fig2, 'P2_Fig2_clinic_stratified_heatmap_optionE', P2REF+'/P2_Fig2_clinic_stratified_heatmap_optionE.png'),
    'P2_FigS1': ('P2_FigS1_OptionE_profile/make_figure.py', STAGE, 'Okeke_Stage6_Validated_Reporting.zip', 'Okeke_Stage6_Validated_Reporting', {'Reproducibility/P2_FigS1/figure_data_R_logistf.csv':'figure_data_R_logistf.csv'}, None, 'P2_FigS1_adjusted_domain_associations_optionE_profile', P2REF+'/P2_FigS1_adjusted_domain_associations_optionE_profile.png'),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def input_bytes(project, folder, archive, member_root, name):
    f = project / folder / name
    if f.is_file():
        return f.read_bytes()
    for base in (project / ARCH, project / 'R_analysis', project):
        z = base / archive
        if z.is_file():
            with zipfile.ZipFile(z) as source:
                return source.read(member_root+'/'+name)
    raise FileNotFoundError(f'Missing authorised input: {folder}/{name} or {archive}')


def reference_bytes(project, key, ref):
    p = project / ref
    if p.is_file():
        return p.read_bytes()
    if key.startswith('P1'):
        return p1_reference_archive(project, Path(ref).name)
    return input_bytes(project, STAGE, 'Okeke_Stage6_Validated_Reporting.zip', 'Okeke_Stage6_Validated_Reporting', 'Paper2/figures/'+Path(ref).name)


def p1_reference_archive(project, name):
    for base in (project/'Manuscript_1', project/ARCH, project):
        z = base/'Okeke_BJPsych_Open_Complete_Manuscript_V2.zip'
        if z.is_file():
            with zipfile.ZipFile(z) as source:
                return source.read('Publication_Figures/'+name)
    raise FileNotFoundError('Missing latest P1 publication artwork: '+name)


def compare_png(actual, reference, folder):
    from PIL import Image, ImageChops
    with Image.open(actual) as a, Image.open(reference) as b:
        a, b = a.convert('RGB'), b.convert('RGB')
        dims = [list(a.size),list(b.size)]
        same = a.size == b.size and ImageChops.difference(a,b).getbbox() is None
        # Diagnostic only: differing renderer, fonts, crop or DPI can change pixels.
        a.thumbnail((1200,1200)); b.thumbnail((1200,1200))
        canvas = Image.new('RGB',(a.width+b.width+20,max(a.height,b.height)), 'white')
        canvas.paste(b,(0,0)); canvas.paste(a,(b.width+20,0))
        canvas.save(folder/'reference_left_candidate_right.png')
        return {'pixel_identical':same,'dimensions_candidate_reference':dims,'review':'visual and numerical review required' if not same else 'identical decoded RGB pixels'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--figure', action='append', choices=list(SPECS), help='Select one or more figures; default all nine')
    parser.add_argument('--fresh-inputs', type=Path, help='Directory of newly constructed inputs, organised by figure key; no frozen input fallback')
    args = parser.parse_args()
    project, output = args.project_root.resolve(), args.output.resolve()
    if output == REPO or REPO in output.parents:
        parser.error('Output must be outside the Git checkout')
    if not project.is_dir(): parser.error('Project root not found')
    keys = args.figure or list(SPECS)
    fresh = args.fresh_inputs.resolve() if args.fresh_inputs else None
    if fresh is not None:
        for key in keys:
            for name in SPECS[key][4].values():
                if not (fresh/key/name).is_file(): parser.error('Missing fresh input: '+key+'/'+name)
    if len(set(keys)) != len(keys): parser.error('Duplicate figure selection')
    # Fail before copying any private inputs if runtime imports are unavailable.
    import numpy, pandas, scipy, statsmodels, matplotlib, PIL
    if 'P2_Fig2' in keys:
        from cmcrameri import cm
        assert cm.lajolla_r.N > 0
    subprocess.run([sys.executable, str(REPO/'scripts/check_code.py')],check=True)
    os.umask(0o077)
    output.mkdir(mode=0o700, parents=False, exist_ok=False)
    report = {'python':sys.version.split()[0], 'packages':{p:metadata.version(p) for p in ['numpy','pandas','scipy','statsmodels','matplotlib','Pillow']}, 'figures':{}}
    if 'P2_Fig2' in keys: report['packages']['cmcrameri']=metadata.version('cmcrameri')
    report['input_mode'] = 'fresh' if fresh is not None else 'frozen'
    for key in keys:
        src,folder,archive,member,inputs,adapt,stem,ref=SPECS[key]
        scratch=output/key; scratch.mkdir()
        for name,destination in inputs.items():
            target=scratch/destination; target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes((fresh/key/destination).read_bytes() if fresh is not None else input_bytes(project,folder,archive,member,name))
        if key == 'P1_Fig1':
            import pandas as pd
            import numpy as np
            from statsmodels.stats.proportion import proportion_confint
            d=pd.read_csv(scratch/'validated_domain_summary.csv')
            lo,hi=proportion_confint(d.n,d.N,method='wilson')
            assert len(d)==12 and np.allclose(d.proportion,d.n/d.N)
            assert np.allclose(d.low95,lo) and np.allclose(d.high95,hi)
        origin=REPO/'code/figures'/src if src else REPO/'scripts/p2_fig1_optionE.py'
        text=origin.read_text(encoding='utf-8')
        if adapt: text=adapt(text)
        script=scratch/'render.py'; script.write_text(text,encoding='utf-8')
        env=dict(os.environ,MPLBACKEND='Agg',MPLCONFIGDIR=str(output/'.mplconfig'))
        subprocess.run([sys.executable,str(script)],cwd=scratch,env=env,check=True)
        png=scratch/(stem+'.png')
        for ext in ('png','pdf','tiff'):
            f=scratch/(stem+'.'+ext)
            if not f.is_file() or f.stat().st_size==0: raise RuntimeError(f'Missing output: {f.name}')
        reference=scratch/'approved_reference.png'; reference.write_bytes(reference_bytes(project,key,ref))
        result=compare_png(png,reference,scratch)
        result.update({'input_sha256':{n:sha(scratch/n) for n in inputs.values()},'source_sha256':sha(origin),'render_script_sha256':sha(script),'candidate_png_sha256':sha(png),'reference_png_sha256':sha(reference)})
        report['figures'][key]=result
        (output/'figure_render_report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(key+': rendered; '+result['review'],flush=True)
    print(f'{len(keys)} of {len(keys)} selected figure candidates rendered. Review paired PNGs locally.')
    print('Rendering is not a full visual or numerical validation; input mode: '+report['input_mode']+'.')


if __name__=='__main__': main()
