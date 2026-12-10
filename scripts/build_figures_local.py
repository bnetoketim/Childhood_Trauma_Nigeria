#!/usr/bin/env python3
"""Generate the nine plotting inputs from fresh SAV-derived records/reporting tables."""
import argparse
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import numpy as np
import pandas as pd
from reproduce_figures_local import SPECS, REPO, input_bytes, sha

K=['PA','EA','SA','PN','EN']

def build(D, stage):
    def read(part, name):
        return pd.read_csv(stage/part/'tables'/f'{name}.csv')
    out={}
    def add(key,name,frame): out[(key,name)]=frame
    add('P1_Fig1','validated_domain_summary.csv',read('Paper1','P1_T2_domain_summary'))
    for k in K:
        add('P1_Fig2',f'score_data/P1_{k}_individual_scores.csv',pd.DataFrame({'Controls':np.sort(D.loc[D.case==0,k+'_score']), 'Cases':np.sort(D.loc[D.case==1,k+'_score'])}))
    add('P1_Fig3','validated_burden_counts.csv',read('Paper1','P1_T4_burden_counts'))
    b=read('Paper1','P1_T4_burden_models').rename(columns={'OR':'adjusted_OR','low95':'lower95','high95':'upper95'})
    cols=['burden_category','category_n','adjusted_OR','lower95','upper95','p','reference']
    b['reference']=False
    zero=pd.DataFrame([['0',int(D.burden.eq(0).sum()),1.,np.nan,np.nan,np.nan,True]],columns=cols)
    add('P1_Fig4','figure_data.csv',pd.concat([zero,b[cols]],ignore_index=True))
    c=read('Paper1','P1_S_cooccurrence');c['percent']=100*c.n/c.N
    add('P1_FigS1','cooccurrence_counts_and_percent.csv',c)
    pat=D[K].astype(int).astype(str).agg(''.join,axis=1)
    x=pd.crosstab(pat,D.case).reindex(columns=[0,1],fill_value=0).rename(columns={0:'controls_n',1:'cases_n'}).rename_axis('pattern').reset_index()
    x['pooled_n']=x.controls_n+x.cases_n;x=x.sort_values(['pooled_n','pattern'],ascending=[False,True]).reset_index(drop=True);x.insert(0,'rank',np.arange(1,len(x)+1))
    for i,k in enumerate(K): x[k]=x.pattern.str[i].astype(int)
    x['burden']=x[K].sum(axis=1);x['combination']=[' + '.join(k for k,v in zip(K,r) if v) for r in x[K].to_numpy()]
    for label,g in [('controls',0),('cases',1)]:
        x[label+'_N']=int(D.case.eq(g).sum());x[label+'_percent']=100*x[label+'_n']/x[label+'_N']
    add('P1_FigS2','exact_combinations.csv',x)
    a=read('Paper2','P2_T2_T3_factor_proportions');p=a[a.clinic.eq('Pooled')]; rows=[]
    for factor,d in p.groupby('factor',sort=False):
        d=d.sort_values('category_code');ref=d.iloc[0]
        for q in d.iloc[1:].itertuples():
            rows.append([factor,q.label,ref.category,q.category,ref.met,ref.N,100*ref.proportion,100*ref.low95,100*ref.high95,q.met,q.N,100*q.proportion,100*q.low95,100*q.high95,100*(q.proportion-ref.proportion)])
    add('P2_Fig1','validated_pooled_contrasts.csv',pd.DataFrame(rows,columns='factor label reference comparison ref_met ref_N ref_percent ref_lower95 ref_upper95 comp_met comp_N comp_percent comp_lower95 comp_upper95 difference_pp'.split()))
    a.clinic=a.clinic.replace({'Controls':'General outpatients','Cases':'Psychiatric cases'});a['percent']=100*a.proportion;a['small_N']=a.N<10
    add('P2_Fig2','validated_clinic_proportions.csv',a)
    d=read('Paper2','P2_S_domain_exploratory_profile').rename(columns={'aOR':'OR','lower95':'low95','upper95':'high95','BH_q':'BH_all_contrasts'})
    add('P2_FigS1','figure_data_R_logistf.csv',d[['factor','label','category','reference','domain','n','OR','low95','high95','p','BH_all_contrasts']])
    return out

def compare_inputs(frames,project):
    results={}
    for key,(_,folder,archive,member,inputs,_,_,_) in SPECS.items():
        for name,dest in inputs.items():
            a=frames[key,dest].copy();b=pd.read_csv(io.BytesIO(input_bytes(project,folder,archive,member,name)),dtype={'pattern':str})
            # Preserve reference row order, including exact-pattern tie breaks.
            assert set(a.columns)==set(b.columns),f'{key}: columns differ'
            a=a[b.columns].reset_index(drop=True)
            for col in b:
                if pd.api.types.is_numeric_dtype(b[col]) and not pd.api.types.is_bool_dtype(b[col]):
                    np.testing.assert_allclose(pd.to_numeric(a[col]),b[col],rtol=1e-6,atol=1e-12,equal_nan=True,err_msg=f'{key}/{dest}/{col}')
                else:
                    assert a[col].fillna('').astype(str).equals(b[col].fillna('').astype(str)),f'{key}/{dest}/{col}: labels or flags differ'
            for col in ('BH_all_contrasts',):
                if col in b: assert (a[col]<.05).equals(b[col]<.05)
            results[f'{key}/{dest}']=True
    assert len(results)==13
    return results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('project-root','reconstruction','reporting','output'): p.add_argument('--'+arg,type=Path,required=True)
    a=p.parse_args();project,rec,reporting,out=(getattr(a,x).resolve() for x in ('project_root','reconstruction','reporting','output'))
    if out.exists() or out==REPO or REPO in out.parents: p.error('Use a new private workspace outside the checkout')
    inp=rec/'validation/analysis_input_reconstructed.csv';rr=json.loads((rec/'reconstruction_report.json').read_text());pr=json.loads((reporting/'fresh_reporting_report.json').read_text())
    assert rr['pass'] and rr['row_order_identical'] and rr['reconstructed_sha256']==sha(inp)==pr['reconstructed_sha256']
    assert pr['assertions']==290 and len(pr['display_csvs'])==22 and all(pr['display_csvs'].values()) and pr['word_collections']==4
    subprocess.run([sys.executable,str(REPO/'scripts/check_code.py')],check=True)
    os.umask(0o077);out.mkdir(mode=0o700)
    frames=build(pd.read_csv(inp),reporting/'reporting_inputs');checks=compare_inputs(frames,project)
    fresh=out/'fresh_inputs'
    for (key,name),frame in frames.items():
        dest=fresh/key/name;dest.parent.mkdir(parents=True,exist_ok=True);frame.to_csv(dest,index=False)
    print('13/13 newly generated plotting input CSVs agree with frozen references.',flush=True)
    subprocess.run([sys.executable,str(REPO/'scripts/reproduce_figures_local.py'),'--project-root',str(project),'--output',str(out/'rendered'),'--fresh-inputs',str(fresh)],check=True)
    render=json.loads((out/'rendered/figure_render_report.json').read_text());assert set(render['figures'])==set(SPECS)
    for key,r in render['figures'].items():
        for name,h in r['input_sha256'].items(): assert h==sha(fresh/key/name)
    (out/'fresh_figure_report.json').write_text(json.dumps({'reconstructed_sha256':sha(inp),'input_comparisons':checks,'figures_rendered':len(render['figures']),'pixel_identical':sum(r['pixel_identical'] for r in render['figures'].values())},indent=2)+'\n')
    print('Fresh figure gate passed: 13 input comparisons; 9 figures rendered from fresh inputs. Review raster differences; approved artwork unchanged.')

if __name__=='__main__':main()
