#!/usr/bin/env python3
"""Build publication table inputs from verified SAV-derived records and fresh fits."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import numpy as np
import pandas as pd
from scipy.stats import norm
from refit_profiles_local import FACTORS, KEYS

REPO = Path(__file__).resolve().parents[1]
K = list(KEYS)
LAB = ['Any trauma'] + list(KEYS.values())
RFILES = [
 ('stage/R_profile_validation','P1_domain_profile_robustness'),
 ('stage/R_profile_validation','P2_any_profile_robustness'),
 ('stage/R_profile_validation','P2_domains_profile_robustness'),
 ('additional/R_additional_validation','P1_mutually_adjusted'),
 ('additional/R_additional_validation','P1_no_physical_neglect'),
 ('additional/R_additional_validation','P2_no_physical_neglect'),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def wil(n,N):
    p=n/N; z=norm.ppf(.975); c=(p+z*z/(2*N))/(1+z*z/N)
    h=z*np.sqrt(p*(1-p)/N+z*z/(4*N*N))/(1+z*z/N)
    return p,c-h,c+h

def write(df,p):
    p.parent.mkdir(parents=True,exist_ok=True); df.to_csv(p,index=False)

def source_diagnostics(sav,rec,out):
    # Re-execute only the source item audit and bootstrap from the original R script.
    # No historical paired or Wald model is run. Original source remains unchanged.
    src=(REPO/'code/historical_base/03_validate_in_R.R').read_text()
    boundary="} else cat('Running on reconstructed CSV only; original item-level validation skipped.\\n')"
    assert src.count(boundary)==1
    with tempfile.TemporaryDirectory(prefix='reliability_',dir=out) as t:
        t=Path(t); (t/'validation').mkdir()
        shutil.copyfile(rec/'validation/analysis_input_reconstructed.csv',t/'validation/analysis_input_reconstructed.csv')
        code=t/'bootstrap.R'
        # The historical R crude GLM function uses the default IRLS convergence
        # convention. Reproduce it rather than substitute a closed-form CI.
        ml_start=src.index('ML <- function(d,y,x,adj=character()) {')
        ml_end=src.index('\nwilson <- function',ml_start)
        code.write_text(src.split(boundary)[0]+'} else stop("SAV required")\n'+src[ml_start:ml_end]+"\n"+"""
crude <- do.call(rbind,lapply(seq_along(c('any',keys)),function(i) {
  k <- c('any',keys)[i]; l <- c('Any trauma',labs)[i]
  cbind(domain=l,model='Crude ML',ML(D,'case',k))
}))
W(crude,'P1_crude_ML')
""")
        subprocess.run(['Rscript',str(code),str(sav)],cwd=t,check=True)
        return (pd.read_csv(t/'R_validation/S_CTQ_reliability.csv'),pd.read_csv(t/'R_validation/P1_crude_ML.csv'))

def descriptions(D):
    rows=[];bur=[];co=[];exact=[];char=[];char2=[];props=[]
    levels=[('female',2),('marital',3),('education',2),('income',2),('ethnicity',8),('prior',2),('family_mental',2),('stress',2),('alcohol',2)]
    for g in (0,1):
        d=D[D.case==g]; N=len(d)
        for k,l in zip(['any']+K,LAB):
            n=int(d[k].sum()); score=d['total_score' if k=='any' else k+'_score']
            rows.append([g,l,n,N,*wil(n,N),score.median(),score.quantile(.25),score.quantile(.75)])
        for j in range(6):
            n=int((d.burden==j).sum());bur.append([g,j,n,N,*wil(n,N)])
        for k in K:
            for j in K:co.append([g,k,j,int((d[k]*d[j]).sum()),N])
        for pat,n in d[K].astype(str).agg(''.join,axis=1).value_counts().items():exact.append([g,pat,n,N])
        for var,nlev in levels:
            for lev in range(nlev):char.append([g,var,lev,int((d[var]==lev).sum()),int(d[var].notna().sum()),np.nan,np.nan,np.nan,np.nan])
        char.append([g,'age','years',N,N,d.age.mean(),d.age.std(),d.age.median(),d.age.quantile(.75)-d.age.quantile(.25)])
        d=D[D['any']==g]; N=len(d)
        char2.append([g,'age','years',N,N,d.age.mean(),d.age.std(),d.age.median()])
        for var,nlev in [('case',2),('female',2),('marital',3),('education',2),('income',2)]:
            for lev in range(nlev):char2.append([g,var,lev,int((d[var]==lev).sum()),N,np.nan,np.nan,np.nan])
    for k,l,cats in FACTORS:
        for j,cat in enumerate(cats):
            for clinic,mask in [('Pooled',np.ones(len(D),bool)),('Controls',D.case==0),('Cases',D.case==1)]:
                d=D[mask&(D[k]==j)]; N=len(d); n=int(d['any'].sum()); props.append([k,l,cat,j,clinic,n,N,N-n,*wil(n,N)])
    frame=lambda rows,cols:pd.DataFrame(rows,columns=cols.split(','))
    return {
        'Paper1/P1_T1_characteristics':frame(char,'case,variable,level,n,N,mean,sd,median,iqr'),
        'Paper1/P1_T2_domain_summary':frame(rows,'case,domain,n,N,proportion,low95,high95,median_score,q25,q75'),
        'Paper1/P1_T4_burden_counts':frame(bur,'case,burden,n,N,proportion,low95,high95'),
        'Paper1/P1_S_cooccurrence':frame(co,'case,domain1,domain2,n,N'),
        'Paper1/P1_S_exact_patterns':frame(exact,'case,pattern_PA_EA_SA_PN_EN,n,N'),
        'Paper2/P2_T1_characteristics':frame(char2,'trauma,variable,level,n,N,mean,sd,median'),
        'Paper2/P2_T2_T3_factor_proportions':frame(props,'factor,label,category,category_code,clinic,met,N,below,proportion,low95,high95')}

def assemble(D,A,crude,profile,stage,display):
    """All inputs to the archived formatter are newly assembled, not copied frozen tables."""
    tables=descriptions(D); tables['Paper1/S_CTQ_reliability']=A
    val=stage/'Validation'; val.mkdir(parents=True)
    R=[]
    for folder,name in RFILES:
        f=profile/folder/(name+'_logistf.csv'); a=pd.read_csv(f)
        assert a['pass'].all() and a.warnings.fillna('').eq('').all()
        shutil.copyfile(f,val/f.name); R.append(a)
    separate,anyfit,domains,mutual,four1,four2=R
    final=pd.read_csv(profile/'final/R_final_validation/P1_final_profile_logistf.csv')
    assert len(final)==7 and final.all_pass.all() and final.warnings.fillna('').eq('').all()
    ref=pd.read_csv(profile/'final/QC/P1_profile_reference.csv')
    write(ref,display/'QC/P1_profile_reference.csv')
    mcols=['R_OR','R_low95','R_high95','R_p']; dst=['aOR','lower95','upper95','p']
    def standard(a,keys,q=True):
        z=a[keys+['R_n']+mcols+(['R_q'] if q else [])].copy()
        z.columns=keys+['n']+dst+(['BH_q'] if q else []);return z
    sep=standard(separate,['domain']); prime=standard(final.iloc[:1].rename(columns={'contrast':'domain'}),['domain'],False)
    tables['Paper1/P1_T3_primary_and_separate_profile']=pd.concat([prime,sep],ignore_index=True)
    cat=standard(final.iloc[1:4],['contrast'],False); cats=['1','2–3','4–5']; cat['burden_category']=cats;cat['category_n']=[int(D.burden.isin(j).sum()) for j in [[1],[2,3],[4,5]]]
    tables['Paper1/P1_T4_burden_models']=cat.rename(columns=dict(zip(dst,['OR','low95','high95','p']))).drop(columns='contrast')
    sens=standard(final.iloc[[0,4]],['contrast'],False).rename(columns=dict(zip(dst,['OR','low95','high95','p'])));sens['analysis']=['All age/sex','Exclude 6 controls with past illness'];tables['Paper1/P1_S_sensitivity']=sens.drop(columns='contrast')
    q=standard(four1,['variable'],False);q['variable']=q.variable.map({'any4':'Any of four domains','burden4':'Per additional domain (four-domain count)'});tables['Paper1/P1_S_four_domain_sensitivity_profile']=q
    m=standard(mutual,['domain']); tables['Paper1/P1_S_mutually_adjusted_comparison']=sep.merge(m,on=['domain','n'],suffixes=('_separate','_mutual'),validate='one_to_one')
    labels=dict((k,l) for k,l,_ in FACTORS); P=tables['Paper2/P2_T2_T3_factor_proportions'].query('clinic == "Pooled"')
    f=standard(anyfit,['factor','category','reference']); f['label']=f.factor.map(labels)
    for col,src in [('N_ref','N'),('N_category','N'),('prop_ref','proportion'),('prop_category','proportion')]:
        key='reference' if col.endswith('ref') else 'category'; f[col]=[P.loc[(P.factor==r.factor)&(P.category==getattr(r,key)),src].item() for r in f.itertuples()]
    tables['Paper2/P2_T4_adjusted_profile']=f
    g=standard(domains,['factor','category','reference','domain']);g['label']=g.factor.map(labels);tables['Paper2/P2_S_domain_exploratory_profile']=g
    h=standard(four2,['factor','category','reference']);tables['Paper2/P2_S_four_domain_sensitivity_profile']=f[['factor','category','reference','label','n']+dst+['BH_q']].merge(h,on=['factor','category','reference','n'],suffixes=('_five','_four'),validate='one_to_one')
    for name,df in tables.items():
        part,name=name.split('/'); write(df,stage/part/'tables'/(name+'.csv'))
    assert len(crude)==6 and crude.domain.tolist()==LAB and crude.model.eq('Crude ML').all() and crude.convergence.eq(0).all()
    write(crude,stage/'Archive/Paper1/tables/P1_T3_regression_current.csv')


def render_tables(rec,stage,display):
    for name in ('Paper1','Paper2','QC'):(display/name).mkdir(parents=True,exist_ok=True)
    subprocess.run([sys.executable,str(REPO/'code/final_reporting/09_prepare_tables.py'),str(stage),str(rec),str(display)],check=True)


def compare_display(display,refs):
    expected=sorted(p.relative_to(refs) for part in ('Paper1','Paper2') for p in (refs/part).glob('Table*.csv'))
    actual=sorted(p.relative_to(display) for part in ('Paper1','Paper2') for p in (display/part).glob('Table*.csv'))
    assert len(expected)==22 and actual==expected
    result={str(p):(display/p).read_bytes()==(refs/p).read_bytes() for p in expected}
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('sav','reconstruction','profiles','references','output'):p.add_argument('--'+x,required=True,type=Path)
    a=p.parse_args();sav,rec,profile,refs,out=(getattr(a,x).resolve() for x in ('sav','reconstruction','profiles','references','output'))
    if out.exists() or out==REPO or REPO in out.parents:p.error('Use a new private workspace outside the checkout')
    rr=json.loads((rec/'reconstruction_report.json').read_text());pr=json.loads((profile/'profile_refit_report.json').read_text());inp=rec/'validation/analysis_input_reconstructed.csv'
    assert rr['pass'] and rr['row_order_identical'] and rr['source_sha256']==sha(sav) and rr['reconstructed_sha256']==sha(inp)==pr['reconstructed_sha256']==sha(profile/'source/validation/analysis_input_reconstructed.csv')
    assert sum(x['passed'] for x in pr['frozen_comparisons'])==145 and pr['independent_R']=={'comparisons':145,'warnings':0}
    subprocess.run([sys.executable,str(REPO/'scripts/check_code.py')],check=True)
    os.umask(0o077);out.mkdir(mode=0o700)
    D=pd.read_csv(inp);A,crude=source_diagnostics(sav,rec,out);assert len(A)==15
    stage=out/'reporting_inputs';display=out/'publication_tables';assemble(D,A,crude,profile,stage,display);render_tables(rec,stage,display)
    q=pd.read_csv(display/'QC/Stage7_checks.csv');assert len(q)==290 and q['pass'].all()
    matches=compare_display(display,refs/'Okeke_Stage7_PreFreeze')
    report=dict(reconstructed_sha256=sha(inp),assertions=int(q['pass'].sum()),display_csvs=matches,word_collections=sum((display/part/name).is_file() for part,name in [('Paper1','P1_Main_Tables.docx'),('Paper1','P1_Supplementary_Tables.docx'),('Paper2','P2_Main_Tables.docx'),('Paper2','P2_Supplementary_Tables.docx')]))
    (out/'fresh_reporting_report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f"290 assertions passed; {sum(matches.values())}/22 display CSVs byte-identical; {report['word_collections']}/4 Word table collections regenerated.")
    if not all(matches.values()) or report['word_collections']!=4:raise SystemExit('STOP: review display differences in private report before proceeding')
    print('Fresh SAV-derived table gate passed. No frozen results used to build tables; original files unchanged.')

if __name__=='__main__':main()
