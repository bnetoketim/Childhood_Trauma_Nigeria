from pathlib import Path
import numpy as np,pandas as pd
from scipy.optimize import minimize,brentq
from scipy.special import expit
from scipy.stats import chi2
from statsmodels.stats.multitest import multipletests
import sys
# python profile_robustness.py ORIGINAL_ANALYSIS_ROOT OUTPUT_DIRECTORY
root=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
D=pd.read_csv(root/'validation/analysis_input_reconstructed.csv'); D['age10']=(D.age-35)/10
R=root/'R_validation'
def fit(d,y,x,adj):
    q=d[[y,x]+adj].dropna(); Y=q[y].to_numpy(float); X=np.column_stack([np.ones(len(q)),q[[x]+adj].to_numpy(float)]); p=X.shape[1]; assert np.linalg.matrix_rank(X)==p
    def obj(b):
        eta=X@b; mu=expit(eta); w=np.maximum(mu*(1-mu),1e-15); I=X.T@(X*w[:,None]); sign,ld=np.linalg.slogdet(I)
        if sign<=0: return 1e100,np.zeros(p)
        h=w*np.sum((X@np.linalg.inv(I))*X,axis=1); return -(np.sum(Y*eta-np.logaddexp(0,eta))+.5*ld),-X.T@(Y-mu+h*(.5-mu))
    o=minimize(obj,np.zeros(p),jac=True,method='BFGS',options={'gtol':1e-9,'maxiter':1000}); b=o.x; grad=np.max(np.abs(obj(b)[1])); est=b[1]; maxc=0
    def dev(v):
        nonlocal maxc
        def fn(z):
            val,g=obj(np.insert(z,1,v)); return val,np.delete(g,1)
        c=minimize(fn,np.delete(b,1),jac=True,method='BFGS',options={'gtol':1e-9,'maxiter':1000}); maxc=max(maxc,np.max(np.abs(fn(c.x)[1]))); return max(0,2*(c.fun-o.fun))
    f=lambda v:dev(v)-chi2.ppf(.95,1)
    # bracket incrementally; extreme fixed coefficients can produce singular information
    def lim(direction):
        for step in [1,2,4,6,8,10,12]:
            v=est+direction*step
            if f(v)>0:return brentq(f,min(est,v),max(est,v),xtol=1e-8)
        raise RuntimeError('profile not bracketed')
    lo=lim(-1); hi=lim(1); pv=chi2.sf(dev(0),1)
    return dict(profile_OR=np.exp(est),profile_low95=np.exp(lo),profile_high95=np.exp(hi),profile_p=pv,full_gradient_max=grad,constrained_gradient_max=maxc,profile_ok=max(grad,maxc)<1e-4)
keys=dict(zip(['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect'],['PA','EA','SA','PN','EN']))
p1=pd.read_csv(R/'P1_T3_regression.csv'); p1=p1[(p1.model=='Age/sex adjusted Firth') & p1.domain.isin(keys)].copy(); p1=pd.concat([p1.reset_index(drop=True),pd.DataFrame([fit(D,'case',keys[r.domain],['age10','female']) for r in p1.itertuples()])],axis=1); p1['profile_q']=multipletests(p1.profile_p,method='fdr_bh')[1]; p1.to_csv(out/'P1_domain_profile_robustness.csv',index=False)
ref=pd.read_csv(R/'P2_T2_T3_factor_proportions.csv'); ref=ref[ref.clinic=='Pooled'];
for name,df in [('P2_any_profile_robustness',pd.read_csv(R/'P2_T4_factor_models.csv').query('model == "Pooled age/sex + clinic (conditional association)"')),('P2_domains_profile_robustness',pd.read_csv(R/'P2_S_domain_exploratory.csv'))]:
    rows=[]
    for r in df.itertuples():
        sub=ref[ref.factor==r.factor].set_index('category'); a=int(sub.loc[r.reference,'category_code']); b=int(sub.loc[r.category,'category_code']); d=D[D[r.factor].isin([a,b])].copy(); d['x']=(d[r.factor]==b).astype(int); rows.append(fit(d,keys[r.domain] if hasattr(r,'domain') else 'any','x',['age10','female','case']))
    q=pd.concat([df.reset_index(drop=True),pd.DataFrame(rows)],axis=1); q['profile_q']=multipletests(q.profile_p,method='fdr_bh')[1]; old='BH_all_contrasts' if 'domain' in q else 'BH_within_model'; q['BH_status_changed']=(q[old]<.05)!=(q.profile_q<.05); q.to_csv(out/(name+'.csv'),index=False); print(name,len(q),q.profile_ok.sum(),(q[old]<.05).sum(),(q.profile_q<.05).sum(),q.profile_q.min(),q.BH_status_changed.sum(),flush=True)
print('P1',p1.profile_ok.sum(),p1[['domain','profile_OR','profile_low95','profile_high95','profile_q']].to_string(index=False))
