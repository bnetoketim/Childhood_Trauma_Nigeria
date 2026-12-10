#!/usr/bin/env python3
"""Refit the seven final profile-contrast families from reconstructed records.
Frozen outputs are used only after fitting, as comparison references. All data
and outputs stay in a new private workspace. No recorded-pair models are fitted.
"""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize, brentq
from scipy.special import expit
from scipy.stats import chi2
from statsmodels.stats.multitest import multipletests

REPO = Path(__file__).resolve().parents[1]
KEYS = dict(zip(('PA','EA','SA','PN','EN'), ('Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect')))
# Coding definitions from archived 01_reanalyse.py, not from result files.
FACTORS = [
 ('family_structure','Family structure',['Monogamous','Other structures']),
 ('household_size','Childhood household size',['1–5','6–10','>10']),
 ('domestic_work','Live-in domestic work',['No','Yes']),
 ('special_needs','Child with special needs in family',['No','Yes']),
 ('caregiver_trauma','Caregiver childhood maltreatment',['No','Yes','Unknown']),
 ('parent_substance','Parental excessive alcohol/drug use',['No','Yes']),
 ('religiosity','Family religiosity',['None/occasional','Often/always']),
 ('possession_belief','Parental belief in spirit possession',['No','Yes']),
 ('discipline','Inconsistent discipline',['No','Yes']),
 ('monitoring','Parental monitoring',['Low','Moderate','High']),
 ('household_poverty','Childhood household financial hardship',['Comfortable/rich','Poor/very poor']),
 ('community_support','Community/church/NGO support',['None/little','Some','Much/very plentiful']),
 ('community_crime','High-crime community',['No','Yes']),
 ('community_poverty','Poor community',['No','Yes']),
]
ADJ=['age10','female']; ADJ2=ADJ+['case']
FAMILIES=[
 ('stage/QC/P1_domain_profile_robustness.csv','Okeke_Stage6_Consistency/QC/P1_domain_profile_robustness.csv',['domain'],5),
 ('stage/QC/P2_any_profile_robustness.csv','Okeke_Stage6_Consistency/QC/P2_any_profile_robustness.csv',['factor','category','reference'],18),
 ('stage/QC/P2_domains_profile_robustness.csv','Okeke_Stage6_Consistency/QC/P2_domains_profile_robustness.csv',['factor','category','reference','domain'],90),
 ('additional/P1_mutually_adjusted.csv','Okeke_Stage6_Addendum/P1_mutually_adjusted.csv',['domain','variable'],5),
 ('additional/P1_no_physical_neglect.csv','Okeke_Stage6_Addendum/P1_no_physical_neglect.csv',['variable'],2),
 ('additional/P2_no_physical_neglect.csv','Okeke_Stage6_Addendum/P2_no_physical_neglect.csv',['factor','category','reference'],18),
 ('final/QC/P1_profile_reference.csv','Okeke_Stage7_PreFreeze/QC/P1_profile_reference.csv',['contrast'],7),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def load_fit():
    # Reuse the exact common fit function from the three archived Python sources.
    files=['code/profile_validation/profile_robustness.py','code/additional_models/07_additional_models.py','code/final_reporting/08_profile_reference.py']
    funcs=[]
    for file in files:
        tree=ast.parse((REPO/file).read_text())
        nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='fit']
        assert len(nodes)==1
        funcs.append(nodes[0])
    assert len({ast.dump(n,include_attributes=False) for n in funcs})==1,'Archived profile fit functions differ'
    ns=dict(np=np,minimize=minimize,brentq=brentq,expit=expit,chi2=chi2)
    exec(compile(ast.Module(body=[funcs[0]],type_ignores=[]),files[0],'exec'),ns)
    return ns['fit']

def generate(input_file,out):
    fit=load_fit()
    D=pd.read_csv(input_file)
    assert D.shape==(168,47) and not D.duplicated(['pair','case']).any()
    assert D.case.value_counts().to_dict()=={0:84,1:84}
    assert D[list(KEYS)+['age','female','case']].notna().all().all()
    assert (D.burden==D[list(KEYS)].sum(axis=1)).all() and (D['any']==(D.burden>0)).all() and D['any'].sum()==144
    D['age10']=(D.age-35)/10; D['score10']=(D.total_score-25)/10
    D['burden4']=D[['PA','EA','SA','EN']].sum(axis=1); D['any4']=(D.burden4>0).astype(int)
    for k,levels in [('b1',[1]),('b23',[2,3]),('b45',[4,5])]: D[k]=D.burden.isin(levels).astype(int)
    def one(d,y,x,adj,**meta):
        n=len(d[[y,x]+adj].dropna()); result=fit(d,y,x,adj)
        if not result['profile_ok']: raise RuntimeError('Profile convergence check failed')
        return dict(**meta,n=n,**result)
    def write(rows,path,bh=False):
        a=pd.DataFrame(rows)
        if bh:a['profile_q']=multipletests(a.profile_p,method='fdr_bh')[1]
        p=out/path; p.parent.mkdir(parents=True,exist_ok=True); a.to_csv(p,index=False)
    p1=[one(D,'case',k,ADJ,domain=l) for k,l in KEYS.items()]
    write(p1,FAMILIES[0][0],True)
    anyrows=[]; domrows=[]; fourrows=[]; codes=[]
    for k,label,levels in FACTORS:
        assert D[k].dropna().isin(range(len(levels))).all()
        for j,category in enumerate(levels):
            codes.append(dict(factor=k,label=label,category=category,category_code=j,clinic='Pooled'))
            if j==0:continue
            d=D[D[k].isin([0,j])].copy();d['x']=(d[k]==j).astype(int)
            meta=dict(factor=k,category=category,reference=levels[0])
            anyrows.append(one(d,'any','x',ADJ2,**meta))
            for dk,dl in KEYS.items(): domrows.append(one(d,dk,'x',ADJ2,**meta,domain=dl))
            fourrows.append(one(d,'any4','x',ADJ2,**meta))
    write(codes,'stage/Paper2/tables/P2_T2_T3_factor_proportions.csv') # label/code dictionary for R validator only; not a result table
    write(anyrows,FAMILIES[1][0],True);write(domrows,FAMILIES[2][0],True)
    write([one(D,'case',k,[j for j in KEYS if j!=k]+ADJ,domain=l,variable=k) for k,l in KEYS.items()],FAMILIES[3][0],True)
    write([one(D,'case',k,ADJ,variable=k) for k in ['any4','burden4']],FAMILIES[4][0])
    write(fourrows,FAMILIES[5][0],True)
    cases=[('Any maltreatment','any',[],D),('1 domain vs 0','b1',['b23','b45'],D),('2–3 domains vs 0','b23',['b1','b45'],D),('4–5 domains vs 0','b45',['b1','b23'],D),('Exclude six controls with prior illness','any',[],D[~((D.case==0)&(D.prior==1))]),('Per additional domain','burden',[],D),('Per 10 points total CTQ score','score10',[],D)]
    write([one(d,'case',k,adj+ADJ,contrast=name) for name,k,adj,d in cases],FAMILIES[6][0])


def compare(out,refs):
    report=[]
    for path,ref,keys,n in FAMILIES:
        a,b=pd.read_csv(out/path),pd.read_csv(refs/ref)
        assert len(a)==len(b)==n
        a,b=[x.set_index(keys).sort_index() for x in (a,b)]
        assert a.index.is_unique and b.index.is_unique and a.index.equals(b.index)
        ok=(a.n==b.n)&a.profile_ok&b.profile_ok
        for col in ['profile_OR','profile_low95','profile_high95']:
            ok &= np.isfinite(a[col]) & np.isfinite(b[col]) & (a[col]>0)&(b[col]>0)&(abs(np.log(a[col])-np.log(b[col]))<1e-3)
        for col in ['profile_p']+(['profile_q'] if 'profile_q' in a else []):
            ok &= np.isfinite(a[col])&np.isfinite(b[col])&(abs(a[col]-b[col])<=1e-12+1e-3*abs(b[col]))
            if col=='profile_q':ok &= (a[col]<.05)==(b[col]<.05)
        report.append(dict(family=Path(path).stem,contrasts=n,passed=int(ok.sum())))
    return report


def validate_r(out):
    for code,args in [('code/profile_validation/06_profile_validation.R',['source','stage']),('code/additional_models/07_additional_validation.R',['source','stage','additional']),('code/final_reporting/08_validate_final_profiles.R',['source','final'])]:
        subprocess.run(['Rscript',str(REPO/code),*[str(out/a) for a in args]],check=True)
    n=w=0
    for file,expected in [('stage/R_profile_validation/profile_validation_summary.csv',113),('additional/R_additional_validation/additional_validation_summary.csv',25),('final/R_final_validation/summary.csv',7)]:
        d=pd.read_csv(out/file);assert d.numeric_pass.sum()==expected and d.all_pass.all() and d.warnings.sum()==0
        n+=int(d.numeric_pass.sum());w+=int(d.warnings.sum())
    assert n==145 and w==0
    return dict(comparisons=n,warnings=w)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reconstruction',type=Path,required=True);p.add_argument('--references',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args(); rec,refs,out=(x.resolve() for x in (a.reconstruction,a.references,a.output))
    if out==REPO or REPO in out.parents or out.exists():p.error('Use a new private workspace outside the checkout')
    input_file=rec/'validation/analysis_input_reconstructed.csv'; r=json.loads((rec/'reconstruction_report.json').read_text())
    if not r['pass'] or not r['row_order_identical'] or r['reconstructed_sha256']!=sha(input_file):p.error('Reconstruction gate or fingerprint failed')
    for _,ref,_,_ in FAMILIES:
        if not (refs/ref).is_file():p.error('Missing frozen comparison file: '+ref)
    subprocess.run([sys.executable,str(REPO/'scripts/check_code.py')],check=True)
    subprocess.run(['Rscript','-e',"stopifnot(as.character(packageVersion('logistf'))=='1.26.1')"],check=True)
    os.umask(0o077);out.mkdir(mode=0o700);dest=out/'source/validation';dest.mkdir(parents=True)
    shutil.copyfile(input_file,dest/input_file.name)
    generate(dest/input_file.name,out)
    summary=compare(out,refs)
    print('\n'.join(f"{r['family']}: {r['passed']}/{r['contrasts']} frozen profile comparisons" for r in summary),flush=True)
    report=dict(reconstructed_sha256=sha(input_file),python=sys.version.split()[0],frozen_comparisons=summary)
    (out/'profile_refit_report.json').write_text(json.dumps(report,indent=2)+'\n')
    if sum(r['passed'] for r in summary)!=145:raise SystemExit('STOP: frozen profile comparisons failed')
    report['independent_R']=validate_r(out)
    (out/'profile_refit_report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('145/145 fresh Python profile contrasts agree with frozen estimates; 145/145 independent R comparisons passed; zero recorded warnings.')
    print('No paired models fitted. Publication table and figure-input regeneration is a separate gate.')

if __name__=='__main__':main()
