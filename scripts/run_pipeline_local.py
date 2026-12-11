#!/usr/bin/env python3
"""Run the four validated gates consecutively, using private local workspaces."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

REPO=Path(__file__).resolve().parents[1]
SCRIPTS=REPO/'scripts'


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def require(ok,msg):
    if not ok: raise RuntimeError(msg)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('project-root','sav','references','reviewed-figures','table-python','figure-python','output'):
        p.add_argument('--'+arg,type=Path,required=True)
    a=p.parse_args()
    project,sav,refs,reviewed,out=(getattr(a,x).expanduser().resolve() for x in ('project_root','sav','references','reviewed_figures','output'))
    # Do not resolve venv executable symlinks: Python needs the venv location.
    tp,fp=(getattr(a,x).expanduser().absolute() for x in ('table_python','figure_python'))
    require(out!=REPO and REPO not in out.parents and not out.exists() and out.parent.is_dir(),'Use a new private output directory outside the checkout, with an existing parent')
    reference=refs/'Okeke_Complete_Reanalysis/validation/analysis_input_reconstructed.csv'
    require(project.is_dir() and refs.is_dir() and sav.is_file() and reference.is_file(),'Missing project/SAV/reconstruction reference')
    require((reviewed/'figure_render_report.json').is_file(),'Missing previous reviewed figure run')
    require(all(x.is_file() and os.access(x,os.X_OK) for x in (tp,fp)),'Missing virtual environment executable')
    env=dict(os.environ)
    for k in ('PYTHONOPTIMIZE','PYTHONHOME','PYTHONPATH'):env.pop(k,None)
    env['PYTHONNOUSERSITE']='1'
    def call(args,**kw):
        return subprocess.run([str(x) for x in args],cwd=REPO,env=env,check=True,**kw)
    def capture(args): return call(args,stdout=subprocess.PIPE,text=True).stdout
    def git(*args): return capture(['git',*args]).strip()
    require(not git('status','--porcelain'),'Checkout must be clean before running')
    commit=git('rev-parse','HEAD')
    # Check installed direct dependencies and the validated R versions before staging data.
    for exe,req in [(tp,'requirements-table-test.txt'),(fp,'requirements-figures.txt')]:
        call([exe,'-m','pip','check'])
        call([exe,'-c',"from importlib.metadata import version; from pathlib import Path; import sys; pairs=[x.strip().split('==') for x in Path(sys.argv[1]).read_text().splitlines() if x.strip() and not x.lstrip().startswith('#')]; assert all(version(k)==v for k,v in pairs), 'Direct dependency version mismatch'; assert not sys.flags.optimize",REPO/req])
    call(['Rscript','-e',"stopifnot(getRversion() == '4.6.1', as.character(packageVersion('foreign')) == '0.8.91', as.character(packageVersion('logistf')) == '1.26.1')"])
    call([tp,SCRIPTS/'check_code.py'])
    call([tp,SCRIPTS/'check_tracked_files.py'])
    os.umask(0o077);out.mkdir(mode=0o700)
    environment=out/'environment';environment.mkdir()
    for label,exe in [('table',tp),('figure',fp)]:
        (environment/f'python_{label}_freeze.txt').write_text(capture([exe,'-m','pip','freeze','--all']))
        (environment/f'python_{label}_version.txt').write_text(capture([exe,'-c','import platform,sys; print(sys.version); print(platform.platform()); print(platform.machine())']))
    (environment/'R_session.txt').write_text(capture(['Rscript','-e','sessionInfo(); print(installed.packages()[,c("Package","Version")])']))
    (environment/'git_commit.txt').write_text(commit+'\n')
    report={'commit':commit,'source_sha256':sha(sav),'status':'running','stages':{}}
    def save(): (out/'pipeline_report.json').write_text(json.dumps(report,indent=2)+'\n')
    def stage(name,exe,script,*args):
        print('\n=== '+name+' ===',flush=True)
        report['stages'][name]='running';save()
        call([exe,SCRIPTS/script,*args])
        report['stages'][name]='completed';save()
    save()
    rec=out/'01_reconstruction';prof=out/'02_profiles';tables=out/'03_reporting';fig=out/'04_figures'
    try:
        stage('reconstruction',tp,'reconstruct_sav_local.py','--sav',sav,'--reference',reference,'--output',rec)
        stage('profiles',tp,'refit_profiles_local.py','--reconstruction',rec,'--references',refs,'--output',prof)
        stage('reporting',tp,'build_reporting_local.py','--sav',sav,'--reconstruction',rec,'--profiles',prof,'--references',refs,'--output',tables)
        stage('figures',fp,'build_figures_local.py','--project-root',project,'--reconstruction',rec,'--reporting',tables,'--output',fig)
        rr=read(rec/'reconstruction_report.json');pr=read(prof/'profile_refit_report.json');tr=read(tables/'fresh_reporting_report.json');fr=read(fig/'fresh_figure_report.json')
        require(rr['source_sha256']==report['source_sha256']==sha(sav),'Original SAV fingerprint changed')
        require(rr['pass'] and rr['row_order_identical'] and rr['records']==168 and rr['columns']==47,'Reconstruction gate failed')
        require(rr['reconstructed_sha256']==sha(rec/'validation/analysis_input_reconstructed.csv')==pr['reconstructed_sha256']==tr['reconstructed_sha256']==fr['reconstructed_sha256'],'Reconstruction lineage mismatch')
        require(sum(x['passed'] for x in pr['frozen_comparisons'])==145 and pr['independent_R']=={'comparisons':145,'warnings':0},'Profile checks failed')
        require(tr['assertions']==290 and len(tr['display_csvs'])==22 and all(tr['display_csvs'].values()) and tr['word_collections']==4,'Table checks failed')
        require(len(fr['input_comparisons'])==13 and all(fr['input_comparisons'].values()) and fr['figures_rendered']==9,'Figure checks failed')
        stage('candidate_comparison',fp,'compare_figure_runs.py','--previous',reviewed,'--current',fig/'rendered','--report',out/'candidate_comparison.json')
        comparison=read(out/'candidate_comparison.json')
        require(len(comparison)==9,'Incomplete candidate comparison')
        require(git('rev-parse','HEAD')==commit and not git('status','--porcelain'),'Checkout changed during pipeline')
        report.update(status='computational_gates_passed',records=168,columns=47,python_profiles=145,R_profiles=145,R_warnings=0,table_assertions=290,display_csvs=22,word_collections=4,figure_inputs=13,figures_rendered=9,identical_to_approved=fr['pixel_identical'],identical_to_previous=sum(x['decoded_rgb_identical_to_previous_candidate'] for x in comparison.values()),visual_review_pending=[k for k,v in comparison.items() if not v['decoded_rgb_identical_to_previous_candidate']])
        save()
    except BaseException:
        report['status']='failed';save();raise
    print('\nAll four computational gates passed: 168 x 47; 145 Python and 145 R checks; 290 assertions; 22 CSVs; 4 Word collections; 13 plotting inputs; 9 figures.')
    print(f"Previous candidate PNG comparisons: {report['identical_to_previous']}/9 identical.")
    print('Visual review pending: '+(', '.join(report['visual_review_pending']) or 'none relative to previous candidates'))
    print('Private pipeline report and software inventories saved. Approved artwork unchanged.')

if __name__=='__main__':main()
