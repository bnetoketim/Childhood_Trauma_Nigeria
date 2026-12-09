"""Executed independent reanalysis from the coded SPSS export, not from original SAV."""
import sys, pathlib, numpy as np, pandas as pd, scipy, statsmodels, statsmodels.api as sm
from scipy.special import expit
from scipy.optimize import minimize, brentq
from scipy.stats import norm, chi2, fisher_exact, binomtest
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint
P=pathlib.Path(sys.argv[2]); T=P/'tables'; V=P/'validation'; I=P/'prism'; [x.mkdir(parents=True,exist_ok=True) for x in (T,V,I)]
r=pd.read_csv(sys.argv[1]); assert len(r)==168 and r.SerialNumber.nunique()==168
D=pd.DataFrame({'pair':r.Matching_ID,'case':r.CaseControlReversed,'age':r.Age,'female':pd.to_numeric(r.Gender)})
assert (pd.crosstab(D.pair,D.case)==1).all().all() and (D.case.value_counts()==84).all()
items=r.loc[:,'Hunger':'Family_support'].copy(); assert items.shape==(168,28)
a=items.to_numpy(float)+1; a[:,np.array([2,5,7,13,19,26,28])-1]=6-a[:,np.array([2,5,7,13,19,26,28])-1]
keys=['PA','EA','SA','PN','EN']; labels=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']; cuts=[9,12,8,9,14]; bands=[[7,9,12],[8,12,15],[5,8,12],[7,9,12],[9,14,17]]
inds=[[9,11,12,15,17],[3,8,14,18,25],[20,21,23,24,27],[1,2,4,6,26],[5,7,13,19,28]]
stored=['PhysicalAbTotal','EmotionAbTotal','SexualAbTotal','NeglectPhyT','NeglectEmoT']; flags=['PhysicalAbus','EmotionAbus','SexAbuse','NeglectPhy','NeglectEmo']; grades=['GradPhyAbuse','GradEmotion','GradSexual','GradNeglectPhy','GradNeglectEmo']; audit=[]; rel=[]
def alpha(x): return x.shape[1]/(x.shape[1]-1)*(1-np.var(x,axis=0,ddof=1).sum()/np.var(x.sum(axis=1),ddof=1))
rng=np.random.default_rng(20261206)
for k,l,c,b,idx,s,f,g in zip(keys,labels,cuts,bands,inds,stored,flags,grades):
 x=a[:,np.array(idx)-1]; assert np.isfinite(x).all() and ((x>=1)&(x<=5)).all(); D[k+'_score']=x.sum(axis=1).astype(int); D[k]=(D[k+'_score']>=c).astype(int); D[k+'_grade']=np.searchsorted(np.array(b),D[k+'_score'],side='left'); audit.append([l,len(x),sum(D[k+'_score']!=r[s]),sum(D[k]!=r[f]),sum(D[k+'_grade']!=r[g])]);
 for group,mask in [('All',np.ones(len(r),bool)),('Controls',D.case==0),('Cases',D.case==1)]:
  xx=x[mask]; bs=[alpha(xx[rng.integers(len(xx),size=len(xx))]) for _ in range(1000)]; rel.append([l,group,len(xx),alpha(xx),*np.nanquantile(bs,[.025,.975])])
D['burden']=D[keys].sum(axis=1); D['any']=(D.burden>0).astype(int); D['total_score']=D[[k+'_score' for k in keys]].sum(axis=1); assert (D.burden==r.TotalAbuse).all() and (D['any']==r.ChildTruama).all(); assert sum(z[3] for z in audit)==0
D['ghq']=r.loc[:,'Concentrate':'Feeling_happy'].apply(lambda x:(x>=2).sum() if x.notna().all() else np.nan,axis=1); assert (D.loc[D.case==0,'ghq']<4).all(); D['denial']=items.iloc[:,[9,15,21]].apply(lambda x:(x==4).sum() if x.notna().all() else np.nan,axis=1)
D['prior']=r.Past_Hx_of_mental_ds; D['family_mental']=r.Family_Hx_of_mental_ds; D['marital']=r.MaritalStatusCat; D['education']=(r.Education>=3).astype(int); D['income']=(r.Income>=70000).astype(int); D['ethnicity']=r.Ethnicity; D['stress']=r.Emotional_stress; D['alcohol']=r.AlcoholUseCat; D['drug']=r.Hard_DrugCat
spec=[('family_structure','Family structure',(r.Family_Type>0).astype(int),['Monogamous','Other structures']),('household_size','Childhood household size',pd.cut(r.HouseholdNos,[-np.inf,5,10,np.inf],labels=False).where(r.HouseholdNos>0),['1–5','6–10','>10']),('domestic_work','Live-in domestic work',r.House_help,['No','Yes']),('special_needs','Child with special needs in family',r.Special_needs_child,['No','Yes']),('caregiver_trauma','Caregiver childhood maltreatment',r.Abused_parents,['No','Yes','Unknown']),('parent_substance','Parental excessive alcohol/drug use',r.Parents_subst_abuse,['No','Yes']),('religiosity','Family religiosity',(r.Religious_family>=2).astype(int),['None/occasional','Often/always']),('possession_belief','Parental belief in spirit possession',r.Evil_spirit_children,['No','Yes']),('discipline','Inconsistent discipline',r.Unfair_discipline,['No','Yes']),('monitoring','Parental monitoring',r.Parental_monitoring,['Low','Moderate','High']),('household_poverty','Childhood household financial hardship',(r.Poverty<2).astype(int),['Comfortable/rich','Poor/very poor']),('community_support','Community/church/NGO support',pd.cut(r.Community_support,[-np.inf,1,2,np.inf],labels=False),['None/little','Some','Much/very plentiful']),('community_crime','High-crime community',r.Crime_community,['No','Yes']),('community_poverty','Poor community',r.Poor_community,['No','Yes'])]
for k,l,v,lv in spec:D[k]=v
# pseudonymise pair numbers (not recruitment verification); exclude original serials and text
D['pair']=pd.factorize(D.pair,sort=True)[0]+1
D.to_csv(V/'analysis_input_reconstructed.csv',index=False)
def save(rows,cols,name):
 x=pd.DataFrame(rows,columns=cols); x.to_csv(T/(name+'.csv'),index=False); return x
save(audit,['domain','n','stored_score_mismatches','stored_flag_mismatches','stored_severity_mismatches'],'Audit_CTQ')
save(rel,['domain','clinic','n','alpha','bootstrap_low','bootstrap_high'],'S_CTQ_reliability')
# score descriptive summaries and proportion CIs
rows=[]; severity=[]; burden=[]; base=[]
def ci(n,N):return proportion_confint(n,N,method='wilson') if N else (np.nan,np.nan)
for g in [0,1]:
 d=D[D.case==g]
 for k,l in [('any','Any trauma')]+list(zip(keys,labels)):
  n=int(d[k].sum()); lo,hi=ci(n,len(d)); score=d[k+'_score'] if k!='any' else d.total_score
  rows.append([g,l,n,len(d),n/len(d),lo,hi,score.median(),score.quantile(.25),score.quantile(.75)])
  if k!='any':
   for b in range(4):severity.append([g,l,b,int((d[k+'_grade']==b).sum()),len(d)])
 for b in range(6):
  n=int((d.burden==b).sum());burden.append([g,b,n,len(d),n/len(d),*ci(n,len(d))])
 for var,levels in [('female',[0,1]),('marital',[0,1,2]),('education',[0,1]),('income',[0,1]),('ethnicity',list(range(8))),('prior',[0,1]),('family_mental',[0,1]),('stress',[0,1]),('alcohol',[0,1]),('drug',[0,1])]:
  for lev in levels:base.append([g,var,lev,int((d[var]==lev).sum()),d[var].notna().sum(),np.nan,np.nan,np.nan,np.nan])
 base.append([g,'age','years',len(d),len(d),d.age.mean(),d.age.std(),d.age.median(),d.age.quantile(.75)-d.age.quantile(.25)])
counts=save(rows,['case','domain','n','N','proportion','low95','high95','median_score','q25','q75'],'P1_T2_domain_summary'); sev=save(severity,['case','domain','grade','n','N'],'P1_S_severity'); bur=save(burden,['case','burden','n','N','proportion','low95','high95'],'P1_T4_burden_counts'); save(base,['case','variable','level','n','N','mean','sd','median','iqr'],'P1_T1_characteristics')
# Firth penalised logistic: maximises log likelihood + 0.5 log determinant of Fisher information.
# Approximate Wald CIs use inverse expected information at penalised solution; primary profile also computed.
def firth(y,X,target,profile=False):
 y=np.asarray(y,float); X=np.asarray(X,float); n,p=X.shape
 def obj(b,gradient=True):
  eta=X@b; mu=expit(eta); w=np.maximum(mu*(1-mu),1e-15); info=X.T@(X*w[:,None]); sign,ld=np.linalg.slogdet(info)
  if sign<=0:return (1e100,np.zeros(p)) if gradient else 1e100
  ll=np.sum(y*eta-np.logaddexp(0,eta))+.5*ld
  if not gradient:return -ll
  h=w*np.sum((X@np.linalg.inv(info))*X,axis=1); grad=X.T@(y-mu+h*(.5-mu)); return -ll,-grad
 if np.linalg.matrix_rank(X)<p: return [n,np.nan,np.nan,np.nan,np.nan,'rank deficient']
 opt=minimize(obj,np.zeros(p),jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':500}); b=opt.x; mu=expit(X@b); info=X.T@(X*(mu*(1-mu))[:,None]); se=np.sqrt(np.linalg.inv(info)[target,target]); est=b[target]; lo,hi=est-1.959964*se,est+1.959964*se; pval=2*norm.sf(abs(est/se)); status='Firth; Wald CI/p'
 if np.max(np.abs(obj(b)[1]))>1e-5:status+='; convergence check failed'
 if profile:
  def dev(v):
   rest=np.delete(b,target)
   def fn(z):
    a=np.insert(z,target,v); f,g=obj(a); return f,np.delete(g,target)
   o=minimize(fn,rest,jac=True,method='BFGS',options={'gtol':1e-8}) if len(rest) else None
   val=o.fun if o is not None else obj(np.array([v]),False)
   return 2*(val-opt.fun)
  try:
   f=lambda v:dev(v)-chi2.ppf(.95,1); lo=brentq(f,est-25,est); hi=brentq(f,est,est+25); pval=chi2.sf(dev(0),1);status='Firth; penalised profile CI/LR p'
  except Exception:status+='; profile failed'
 return [n,*np.exp([est,lo,hi]),pval,status]
def fit_f(d,y,x,adj=[],profile=False,matched=False):
 d=d[[y,x]+adj].dropna(); X=np.column_stack(([np.ones(len(d))] if not matched else [])+[d[x]]+[d[v] for v in adj]); return firth(d[y],X,0 if matched else 1,profile)
def ml(d,y,x,adj):
 d=d[[y,x]+adj].dropna(); X=sm.add_constant(d[[x]+adj],has_constant='add'); f=sm.GLM(d[y],X,family=sm.families.Binomial()).fit(); b=f.params[x]; lo,hi=f.conf_int().loc[x]; return [len(d),*np.exp([b,lo,hi]),f.pvalues[x],'ML; Wald CI/p']
D['age10']=(D.age-35)/10; D['score10']=(D.total_score-25)/10
models=[]; pairs=[]; sens=[]
for k,l in [('any','Any trauma')]+list(zip(keys,labels))+[('burden','Per additional domain'),('score10','Per 10 points total CTQ score')]:
 for method,adj in [('Crude ML',[]),('Age/sex adjusted ML',['age10','female'])]:models.append([l,method,*ml(D,'case',k,adj)])
 models.append([l,'Age/sex adjusted Firth',*fit_f(D,'case',k,['age10','female'],profile=(k=='any'))])
 # Conditional likelihood for one case/control: each row is a within-pair difference, y=1, no intercept.
 w=D.pivot(index='pair',columns='case',values=[k,'age10']); diff=pd.DataFrame({'y':1,'x':w[k][1]-w[k][0],'age':w.age10[1]-w.age10[0]}); models.append([l,'Recorded-pair Firth + residual age',*fit_f(diff,'y','x',['age'],profile=(k=='any'),matched=True)])
 if k in ['any']+keys:
  tab=pd.crosstab(w[k][1],w[k][0]).reindex(index=[0,1],columns=[0,1],fill_value=0); a1,b1=int(tab.loc[1,0]),int(tab.loc[0,1]); bt=binomtest(a1,a1+b1); lo,hi=bt.proportion_ci(); odds=lambda p:p/(1-p) if p<1 else np.inf; pairs.append([l,int(tab.loc[0,0]),a1,b1,int(tab.loc[1,1]),a1/b1 if b1 else np.inf,odds(lo),odds(hi),bt.pvalue])
modelcols=['domain','model','n','OR','low95','high95','p','method']; m=save(models,modelcols,'P1_T3_regression'); save(pairs,['domain','both_below','case_only','control_only','both_positive','matched_OR','low95','high95','exact_p'],'P1_S_recorded_pairs')
# domain count categories relative 0, fit jointly (not subset separate)
cat=pd.cut(D.burden,[-1,0,1,3,5],labels=['0','1','2–3','4–5']); X=np.column_stack([np.ones(len(D)),*(cat==z for z in ['1','2–3','4–5']),D.age10,D.female]); catres=[]
for j,z in enumerate(['1','2–3','4–5'],1):catres.append([z,int((cat==z).sum()),*firth(D.case,X,j,True)])
bmod=save(catres,['burden_category','category_n','model_n','OR','low95','high95','p','method'],'P1_T4_burden_models')
# sensitivity: prior illness exclusion / denial positive exclusion / covariates in dissertation as noncausal comparison
for name,d,adj in [('All age/sex',D,['age10','female']),('Exclude 6 controls with past illness',D[~((D.case==0)&(D.prior==1))],['age10','female']),('Complete denial score and zero',D[D.denial==0],['age10','female']),('Adult covariate sensitivity (not causal)',D,['age10','female','income','prior','stress','alcohol','drug'])]:sens.append([name,*fit_f(d,'case','any',adj,True)])
save(sens,['analysis','n','OR','low95','high95','p','method'],'P1_S_sensitivity')
# Paper 2 descriptive proportions in fixed pooled sample and within clinic, use all 14, household zeros excluded
p2=[]; assoc=[]; domain=[]; refs=[]; p2base=[]
for y in [0,1]:
 d=D[D['any']==y]; p2base.append([y,'age','years',len(d),len(d),d.age.mean(),d.age.std(),d.age.median()]);
 for var,lv in [('case',[0,1]),('female',[0,1]),('marital',[0,1,2]),('education',[0,1]),('income',[0,1])]:
  for j in lv:p2base.append([y,var,j,int((d[var]==j).sum()),len(d),np.nan,np.nan,np.nan])
save(p2base,['trauma','variable','level','n','N','mean','sd','median'],'P2_T1_characteristics')
for k,l,_,lv in spec:
 for j,z in enumerate(lv):
  for g,mask in [('Pooled',np.ones(len(D),bool)),('Controls',D.case==0),('Cases',D.case==1)]:
   d=D[mask & (D[k]==j)]; N=len(d); n=int(d['any'].sum()); p2.append([k,l,z,j,g,n,N,N-n,n/N if N else np.nan,*ci(n,N)])
  if j==0:continue
  d=D[D[k].isin([0,j])].copy(); d['x']=(d[k]==j).astype(int)
  for name,sub,adj in [('Pooled crude',d,[]),('Pooled age/sex + clinic (conditional association)',d,['age10','female','case']),('Controls crude',d[d.case==0],[]),('Cases crude',d[d.case==1],[])]:
   p0=sub.loc[sub.x==0,'any'].mean(); p1=sub.loc[sub.x==1,'any'].mean(); assoc.append([k,l,z,lv[0],name,int((sub.x==0).sum()),int((sub.x==1).sum()),p0,p1,p1-p0,p1/p0 if p0 else np.nan,*fit_f(sub,'any','x',adj,profile=False)])
  for dom,dl in zip(keys,labels):domain.append([k,l,z,lv[0],dl,*fit_f(d,dom,'x',['age10','female','case'])])
p2=save(p2,['factor','label','category','category_code','clinic','met','N','below','proportion','low95','high95'],'P2_T2_T3_factor_proportions')
a2=save(assoc,['factor','label','category','reference','model','N_ref','N_category','prop_ref','prop_category','crude_difference','crude_ratio','model_n','OR','low95','high95','p','method'],'P2_T4_factor_models'); a2['BH_within_model']=a2.groupby('model').p.transform(lambda x:multipletests(x,method='fdr_bh')[1]);a2.to_csv(T/'P2_T4_factor_models.csv',index=False)
dm=save(domain,['factor','label','category','reference','domain','model_n','OR','low95','high95','p','method'],'P2_S_domain_exploratory');dm['BH_all_contrasts']=multipletests(dm.p,method='fdr_bh')[1];dm.to_csv(T/'P2_S_domain_exploratory.csv',index=False)
# alternate outcomes (>=2 domains and >=4, no preselection) adjusted for clinic/age/sex; binary any high base rate
s2=[]
for k,l,_,lv in spec:
 for j,z in enumerate(lv[1:],1):
  d=D[D[k].isin([0,j])].copy();d['x']=(d[k]==j).astype(int)
  for cutoff in [2,4]:
   d['out']=(d.burden>=cutoff).astype(int);s2.append([l,z,lv[0],cutoff,*fit_f(d,'out','x',['age10','female','case'])])
save(s2,['factor','category','reference','min_domains','model_n','OR','low95','high95','p','method'],'P2_S_burden_sensitivity')
# household zeros as originally recorded, comparison only
hh=[]
for g in ['Pooled','Controls','Cases']:
 for b in range(3):
  d=D[(r.HouseholdCat==b)&((D.case==0) if g=='Controls' else (D.case==1) if g=='Cases' else True)]; n=int(d['any'].sum());hh.append([g,b,n,len(d),n/len(d)])
save(hh,['clinic','original_category','n','N','proportion'],'P2_S_household_as_recorded')
# five domain exact combinations and inclusive intersections
patterns=[]; matrix=[]
for g in [0,1]:
 d=D[D.case==g]; v=d[keys].astype(str).agg(''.join,axis=1).value_counts();
 for pat,n in v.items():patterns.append([g,pat,n,len(d)])
 for i in keys:
  for j in keys:matrix.append([g,i,j,int((d[i]*d[j]).sum()),len(d)])
save(patterns,['case','pattern_PA_EA_SA_PN_EN','n','N'],'P1_S_exact_patterns');save(matrix,['case','domain1','domain2','n','N'],'P1_S_cooccurrence')
# Prism tables with descriptive values and asymmetrical absolute confidence limits
p=counts.copy();p[['proportion','low95','high95']]*=100
p.pivot(index='domain',columns='case',values=['proportion','low95','high95']).to_csv(I/'P1_domain_CI_long_to_wide.csv');p.to_csv(I/'P1_domain_CI_long.csv',index=False)
bur.pivot(index='burden',columns='case',values='proportion').mul(100).rename(columns={0:'Controls',1:'Cases'}).to_csv(I/'P1_burden_percent.csv')
for k in keys:pd.DataFrame({'Controls':np.sort(D.loc[D.case==0,k+'_score']),'Cases':np.sort(D.loc[D.case==1,k+'_score'])}).to_csv(I/f'P1_{k}_individual_scores.csv',index=False)
sev.assign(percent=lambda q:100*q.n/q.N).to_csv(I/'P1_severity_long.csv',index=False)
p2p=p2.copy();p2p[['proportion','low95','high95']]*=100;p2p.to_csv(I/'P2_factor_percent_CI_long.csv',index=False);p2p.pivot(index=['label','category'],columns='clinic',values='proportion').to_csv(I/'P2_factor_heatmap_percent.csv')
# audit log
(V/'audit.txt').write_text(f'Source: coded workbook Source_codes, 168 rows, {r.shape[1]} columns. Original SAV inaccessible in this runtime.\nCTQ: all 840 flags agree; {sum(z[2] for z in audit)} total and {sum(z[4] for z in audit)} severity discrepancy.\nAny trauma cases={D.loc[D.case==1,"any"].sum()}, controls={D.loc[D.case==0,"any"].sum()}.\nHousehold zero={sum(r.HouseholdNos==0)}; missing for that item only.\nPrior illness controls={sum((D.case==0)&(D.prior==1))}. GHQ complete controls=84, cases={D.loc[D.case==1,"ghq"].notna().sum()}.\nDenial missing={D.denial.isna().sum()}. HardDrugCat differs from Hard_DrugCat in {sum(r.HardDrugCat!=r.Hard_DrugCat)} rows; use Hard_DrugCat, matches thesis 26 positive.\nPython {sys.version}\npandas {pd.__version__}; scipy {scipy.__version__}; statsmodels {statsmodels.__version__}\nR not executed; Prism not executed.\n')
print(m[m.domain=='Any trauma'].to_string(index=False)); print(bmod.to_string(index=False)); print(a2[a2.model.str.startswith('Pooled age')][['label','category','OR','low95','high95','p','BH_within_model']].to_string(index=False)); print('all tables generated')
# Additional secondary-domain multiplicity and Prism-friendly flat tables.
sel=m.domain.isin(labels);m['BH_five_secondary_domains']=np.nan
for model in m.model.unique():
 mask=sel&m.model.eq(model);m.loc[mask,'BH_five_secondary_domains']=multipletests(m.loc[mask,'p'],method='fdr_bh')[1]
m.to_csv(T/'P1_T3_regression.csv',index=False)
a=counts[counts.case==0];b=counts[counts.case==1]
pd.DataFrame({'Domain':a.domain.values,'Controls_percent':a.proportion.values*100,'Controls_lower':a.low95.values*100,'Controls_upper':a.high95.values*100,'Cases_percent':b.proportion.values*100,'Cases_lower':b.low95.values*100,'Cases_upper':b.high95.values*100}).to_csv(I/'P1_domain_percent_absolute_CI.csv',index=False)
a=p2[p2.clinic=='Pooled'];o=pd.DataFrame({'Category':a.label+': '+a.category})
for g in ['Pooled','Controls','Cases']:
 x=p2[p2.clinic==g]
 for c in ['proportion','low95','high95']:o[g+'_'+c]=x[c].values*100
 o[g+'_n']=x.met.values;o[g+'_N']=x.N.values
o.to_csv(I/'P2_all_categories_absolute_CI.csv',index=False)
