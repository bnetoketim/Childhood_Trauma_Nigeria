from pathlib import Path
import numpy as np,pandas as pd
from scipy.optimize import minimize,brentq
from scipy.special import expit
from scipy.stats import chi2
from statsmodels.stats.multitest import multipletests
import sys
import zipfile
from io import BytesIO
archive=Path(sys.argv[1]); stage=Path(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(archive) as z:
    D=pd.read_csv(z.open('Okeke_Complete_Reanalysis/validation/analysis_input_reconstructed.csv'))
D['age10']=(D.age-35)/10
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

from statsmodels.stats.outliers_influence import variance_inflation_factor
keys=['PA','EA','SA','PN','EN']; labels=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']
assert len(D)==168 and D[keys+['age10','female','case']].notna().all().all()
rows=[]
for k,l in zip(keys,labels):
    rows.append(dict(domain=l,variable=k,n=len(D),**fit(D,'case',k,[j for j in keys if j!=k]+['age10','female'])))
a=pd.DataFrame(rows); a['profile_q']=multipletests(a.profile_p,method='fdr_bh')[1]
b=pd.read_csv(stage/'QC/P1_domain_profile_robustness.csv')[['domain','profile_OR','profile_low95','profile_high95','profile_p','profile_q']].rename(columns={c:'separate_'+c for c in ['profile_OR','profile_low95','profile_high95','profile_p','profile_q']})
a.merge(b,on='domain',validate='one_to_one').to_csv(out/'P1_mutually_adjusted.csv',index=False)
X=np.column_stack([np.ones(len(D)),D[keys+['age10','female']]])
pd.DataFrame({'variable':keys+['age10','female'],'VIF':[variance_inflation_factor(X,j) for j in range(1,X.shape[1])]}).to_csv(out/'P1_mutual_VIF.csv',index=False)
D[keys].corr().to_csv(out/'P1_domain_phi.csv')
D['burden4']=D[['PA','EA','SA','EN']].sum(axis=1); D['any4']=(D.burden4>0).astype(int)
rows=[]
for k in ['any4','burden4']:
    rows.append(dict(variable=k,n=len(D),**fit(D,'case',k,['age10','female'])))
pd.DataFrame(rows).to_csv(out/'P1_no_physical_neglect.csv',index=False)
D.groupby('case').agg(N=('case','size'),any4=('any4','sum'),any5=('any','sum')).to_csv(out/'P1_no_physical_neglect_counts.csv')
ref=pd.read_csv(stage/'Paper2/tables/P2_T2_T3_factor_proportions.csv').query('clinic == "Pooled"'); a=pd.read_csv(stage/'QC/P2_any_profile_robustness.csv')
rows=[]
for r in a.itertuples():
    s=ref[ref.factor==r.factor].set_index('category'); k0=int(s.loc[r.reference,'category_code']); k1=int(s.loc[r.category,'category_code']); d=D[D[r.factor].isin([k0,k1])].copy(); d['x']=(d[r.factor]==k1).astype(int)
    rows.append(dict(factor=r.factor,category=r.category,reference=r.reference,n=len(d),**fit(d,'any4','x',['age10','female','case'])))
z=pd.DataFrame(rows); z['profile_q']=multipletests(z.profile_p,method='fdr_bh')[1]; z.to_csv(out/'P2_no_physical_neglect.csv',index=False)
assert all(pd.read_csv(out/f).profile_ok.all() for f in ['P1_mutually_adjusted.csv','P1_no_physical_neglect.csv','P2_no_physical_neglect.csv'])
