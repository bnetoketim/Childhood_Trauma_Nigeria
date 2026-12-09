from pathlib import Path
import sys
import numpy as np,pandas as pd
from scipy.optimize import minimize,brentq
from scipy.special import expit
from scipy.stats import chi2
root=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
D=pd.read_csv(root/'validation/analysis_input_reconstructed.csv'); D['age10']=(D.age-35)/10; D['score10']=(D.total_score-25)/10
D['b1']=(D.burden==1).astype(int); D['b23']=D.burden.between(2,3).astype(int); D['b45']=D.burden.between(4,5).astype(int)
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


rows=[]
for name,k,adj,d in [('Any maltreatment','any',[],D),('1 domain vs 0','b1',['b23','b45'],D),('2–3 domains vs 0','b23',['b1','b45'],D),('4–5 domains vs 0','b45',['b1','b23'],D),('Exclude six controls with prior illness','any',[],D[~((D.case==0)&(D.prior==1))]),('Per additional domain','burden',[],D),('Per 10 points total CTQ score','score10',[],D)]:
 rows.append(dict(contrast=name,n=len(d),**fit(d,'case',k,adj+['age10','female'])))
a=pd.DataFrame(rows); assert a.profile_ok.all(); a.to_csv(out/'P1_profile_reference.csv',index=False); print(a.to_string(index=False))
