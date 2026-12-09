from pathlib import Path
import pandas as pd, numpy as np, sys, csv
from scipy.stats import norm
from statsmodels.stats.multitest import multipletests
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_ORIENT
s=Path(sys.argv[1]); d=Path(sys.argv[2]); out=Path(sys.argv[3]); D=pd.read_csv(d/'validation/analysis_input_reconstructed.csv'); keys=['PA','EA','SA','PN','EN']; names=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']; namekey=dict(zip(['Any trauma']+names,['any']+keys)); checks=[]
def check(label,ok):
 checks.append((label,bool(ok))); assert ok,label
def read(p,f):return pd.read_csv(s/p/'tables'/f)
def close(a,b):return np.allclose(a,b,rtol=1e-6,atol=1e-10,equal_nan=True)
def bh(p):return multipletests(p,method='fdr_bh')[1]
def fmtp(x):return '—' if pd.isna(x) else (f'{x:.2e}' if x<.001 else f'{x:.4f}')
def orci(x,l,h):return f'{x:.2f} ({l:.2f}–{h:.2f})'
def pct(n,N):return f'{int(n)}/{int(N)} ({100*n/N:.1f})'
def wil(n,N):
 p=n/N; z=norm.ppf(.975); c=(p+z*z/(2*N))/(1+z*z/N); h=z*np.sqrt(p*(1-p)/N+z*z/(4*N*N))/(1+z*z/N);return c-h,c+h
def pp(r):return f'{pct(r.n,r.N)}; {100*r.low95:.1f}–{100*r.high95:.1f}'
def num(x):return f'{x:.2f}'.rstrip('0').rstrip('.')
check('168 participants; 84 per clinical group',len(D)==168 and D.case.value_counts().to_dict()=={0:84,1:84})
check('CTQ scores in [5,25]; all five complete',D[[k+'_score' for k in keys]].notna().all().all() and D[[k+'_score' for k in keys]].apply(lambda x:x.between(5,25)).all().all())
for k,t in zip(keys,[9,12,8,9,14]):check(k+' threshold flags',((D[k+'_score']>=t).astype(int)==D[k]).all())
check('Total score, burden, composite',close(D.total_score,D[[k+'_score' for k in keys]].sum(axis=1)) and close(D.burden,D[keys].sum(axis=1)) and close(D['any'],D.burden>0))
check('Control GHQ negative and six prior illness',D.loc[D.case==0,'ghq'].between(0,3).all() and D.loc[D.case==0,'prior'].sum()==6)
check('Household-specific missingness',D.household_size.isna().sum()==3 and D.loc[D.case==0,'household_size'].isna().sum()==1)
P1='Paper1';P2='Paper2'; T1=read(P1,'P1_T1_characteristics.csv'); T2=read(P1,'P1_T2_domain_summary.csv'); T3=read(P1,'P1_T3_primary_and_separate_profile.csv'); B=read(P1,'P1_T4_burden_counts.csv'); BM=read(P1,'P1_T4_burden_models.csv'); M=read(P1,'P1_S_mutually_adjusted_comparison.csv'); S=read(P1,'P1_S_four_domain_sensitivity_profile.csv'); prior=read(P1,'P1_S_sensitivity.csv'); C=read(P1,'P1_S_cooccurrence.csv'); E=pd.read_csv(s/P1/'tables/P1_S_exact_patterns.csv',dtype={'pattern_PA_EA_SA_PN_EN':str}); A=read(P1,'S_CTQ_reliability.csv'); P=read(P2,'P2_T2_T3_factor_proportions.csv'); F=read(P2,'P2_T4_adjusted_profile.csv'); G=read(P2,'P2_S_domain_exploratory_profile.csv'); H=read(P2,'P2_S_four_domain_sensitivity_profile.csv'); P21=read(P2,'P2_T1_characteristics.csv'); ref=pd.read_csv(out/'QC/P1_profile_reference.csv');
for i,r in T2.iterrows():
 z=D[D.case==r.case]; k=namekey[r.domain]; n=z[k].sum(); score=z['total_score' if k=='any' else k+'_score']; check(f'P1 T2 {r.case} {k}',n==r.n and len(z)==r.N and close([n/len(z),*wil(n,len(z)),*score.quantile([.5,.25,.75])],[r.proportion,r.low95,r.high95,r.median_score,r.q25,r.q75]))
for r in B.itertuples():
 z=D[D.case==r.case]; n=(z.burden==r.burden).sum();check(f'P1 burden {r.case} {r.burden}',n==r.n and len(z)==r.N and close(wil(n,len(z)),[r.low95,r.high95]))
for r in C.itertuples():check(f'P1 cooccurrence {r.case} {r.domain1} {r.domain2}',((D.case==r.case)&(D[r.domain1]==1)&(D[r.domain2]==1)).sum()==r.n and r.N==84)
pat=D[keys].astype(str).agg(''.join,axis=1); check('Exact patterns complete, 22 unique',pat.nunique()==22 and E.n.sum()==168 and all(((D.case==r.case)&(pat==r.pattern_PA_EA_SA_PN_EN)).sum()==r.n for r in E.itertuples()))
for df,groupcol,sourcegroup in [(T1,'case','case'),(P21,'trauma','any')]:
 for r in df.itertuples():
  z=D[D[sourcegroup]==getattr(r,groupcol)]; check(f'Characteristics {groupcol} {getattr(r,groupcol)} {r.variable} {r.level}',(len(z)==r.N and close([z.age.mean(),z.age.std()],[r.mean,r.sd])) if r.variable=='age' else (len(z)==r.N and (z[r.variable]==int(r.level)).sum()==r.n))
for r in P.itertuples():
 z=D if r.clinic=='Pooled' else D[D.case==(r.clinic=='Cases')]; z=z[z[r.factor]==r.category_code];check(f'P2 {r.factor} {r.category} {r.clinic}',len(z)==r.N and z['any'].sum()==r.met and r.below==r.N-r.met and close(wil(r.met,r.N),[r.low95,r.high95]))
for r in F.itertuples():
 p=P[(P.factor==r.factor)&(P.clinic=='Pooled')].set_index('category'); check('P2 contrast denominators '+r.factor+' '+r.category,r.N_ref==p.loc[r.reference,'N'] and r.N_category==p.loc[r.category,'N'] and r.n==r.N_ref+r.N_category and close([r.prop_ref,r.prop_category],p.loc[[r.reference,r.category],'proportion']))
for df,p,q in [(T3.iloc[1:],'p','BH_q'),(M,'p_mutual','BH_q_mutual'),(M,'p_separate','BH_q_separate'),(F,'p','BH_q'),(G,'p','BH_q'),(H,'p_four','BH_q_four'),(H,'p_five','BH_q_five')]:check('BH family '+q+' '+str(len(df)),close(bh(df[p]),df[q]))
# Join to exact R output, rather than depend on table order.
for df,fn,k,cols in [(T3.iloc[1:],'P1_domain_profile_robustness_logistf.csv',['domain'],['aOR','lower95','upper95','p','BH_q']),(F,'P2_any_profile_robustness_logistf.csv',['factor','category','reference'],['aOR','lower95','upper95','p','BH_q']),(G,'P2_domains_profile_robustness_logistf.csv',['factor','category','reference','domain'],['aOR','lower95','upper95','p','BH_q'])]:
 r=pd.read_csv(s/'Validation'/fn); a=df.merge(r[k+['R_OR','R_low95','R_high95','R_p','R_q']],on=k,validate='one_to_one'); check(fn+' numerical reporting match',len(a)==len(df) and close(a[cols],a[['R_OR','R_low95','R_high95','R_p','R_q']]))
# Reconcile remaining families by their identifiers and inspect schema if necessary
r=pd.read_csv(s/'Validation/P1_mutually_adjusted_logistf.csv'); a=M.merge(r[['domain','R_OR','R_low95','R_high95','R_p','R_q']],on='domain',validate='one_to_one'); check('P1 mutual vs Mac',close(a[['aOR_mutual','lower95_mutual','upper95_mutual','p_mutual','BH_q_mutual']],a[['R_OR','R_low95','R_high95','R_p','R_q']]))
r=pd.read_csv(s/'Validation/P2_no_physical_neglect_logistf.csv'); a=H.merge(r[['factor','category','reference','R_OR','R_low95','R_high95','R_p','R_q']],on=['factor','category','reference'],validate='one_to_one'); check('P2 four-domain vs Mac',close(a[['aOR_four','lower95_four','upper95_four','p_four','BH_q_four']],a[['R_OR','R_low95','R_high95','R_p','R_q']]))
r=pd.read_csv(s/'Validation/P1_no_physical_neglect_logistf.csv'); check('P1 four-domain vs Mac',close(S[['aOR','lower95','upper95','p']],r.set_index('variable').loc[['any4','burden4'],['R_OR','R_low95','R_high95','R_p']]))
check('Stage7 primary and category burden unchanged',close(ref.iloc[:1][['profile_OR','profile_low95','profile_high95','profile_p']],T3.iloc[:1][['aOR','lower95','upper95','p']]) and close(ref.iloc[1:4][['profile_OR','profile_low95','profile_high95','profile_p']],BM[['OR','low95','high95','p']]))
check('Stage7 prior illness sensitivity unchanged',close(ref.iloc[4][['profile_OR','profile_low95','profile_high95','profile_p']].astype(float),prior.iloc[1][['OR','low95','high95','p']].astype(float)))
pd.DataFrame(checks,columns=['check','pass']).to_csv(out/'QC/Stage7_checks.csv',index=False)
# table formatting
labels={'female':('Sex',['Male','Female']),'marital':('Marital status',['Single','Married','Divorced/widowed']),'education':('Education',['Secondary or below','Tertiary or above']),'income':('Monthly income (NGN)',['<70,000','≥70,000']),'ethnicity':('Ethnicity',['Ibibio','Annang','Oron','Efik','Igbo','Hausa','Yoruba','Other']),'prior':('Previous mental illness',['No','Yes']),'family_mental':('Family history of mental illness',['No','Yes']),'stress':('Persistent emotional stress',['No','Yes']),'alcohol':('Recorded alcohol-use recode',['No','Yes']),'case':('Clinical group',['General outpatient controls','Psychiatric cases'])}
# Avoid assigning interpretive labels to adult alcohol recode; archive it (not needed for scientific question).
def characteristics(df,g,groups):
 rows=[]
 a=df[df.variable=='age'].set_index(g);rows.append(['Age, years, mean (SD)',*[f'{a.loc[j,"mean"]:.1f} ({a.loc[j,"sd"]:.1f})' for j in groups]])
 for k,(lab,lv) in labels.items():
  q=df[df.variable==k];
  if q.empty or k=='alcohol':continue
  for j,v in enumerate(lv):
   a=q[q.level.astype(str)==str(j)].set_index(g); rows.append([f'{lab}: {v}',*[f'{int(a.loc[h,"n"])} ({100*a.loc[h,"n"]/a.loc[h,"N"]:.1f})' for h in groups]])
 return rows
# source labels preserve existing encoding; slightly more explicit where appropriate
flabel={'special_needs':'Child with special needs in household','possession_belief':'Parental belief in respondent/sibling spirit possession','caregiver_trauma':'Reported caregiver childhood abuse/neglect'}
def fl(r):return flabel.get(r.factor,r.label)
def contrast(r):return f'{fl(r)}: {r.category} vs {r.reference}'
# docx table helper. One table or page-sized block per page, header repeating and no split rows.
class Book:
 def __init__(self,p,title,land=False):
  self.p=p; self.d=Document(); self.first=True; self.num=0; sec=self.d.sections[0]; sec.page_width=Inches(11.7 if land else 8.3);sec.page_height=Inches(8.3 if land else 11.7);sec.left_margin=sec.right_margin=Inches(.65);sec.top_margin=sec.bottom_margin=Inches(.65); self.w=10.4 if land else 7; st=self.d.styles['Normal'];st.font.name='Arial';st.font.size=Pt(9);st.paragraph_format.space_after=Pt(3);self.d.styles['Heading 1'].font.name='Arial';self.d.styles['Heading 1'].font.size=Pt(13); self.d.styles['Heading 1'].font.color.rgb=RGBColor.from_string('182D47');sec.header.paragraphs[0].text=title+'  |  Stage 7 • pre-freeze'; sec.header.paragraphs[0].runs[0].font.size=Pt(8); f=sec.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.RIGHT; f.add_run('Page '); fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');f._p.append(fld)
 def table(self,code,title,headers,rows,note,weights=None,page=True,savecsv=True):
  if page and not self.first:self.d.add_page_break()
  self.first=False; self.d.add_heading(f'{code}. {title}',1); t=self.d.add_table(rows=1,cols=len(headers));t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
  if weights is None:weights=[2.5]+[1]*(len(headers)-1)
  widths=[self.w*x/sum(weights) for x in weights];
  for c,w in zip(t.columns,widths):c.width=Inches(w)
  for i,row in enumerate([headers]+rows):
   cells=t.rows[0].cells if i==0 else t.add_row().cells
   tr=t.rows[i]._tr.get_or_add_trPr();tr.append(OxmlElement('w:cantSplit'))
   if i==0:tr.append(OxmlElement('w:tblHeader'))
   for j,(c,v,w) in enumerate(zip(cells,row,widths)):
    c.width=Inches(w);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;p=c.paragraphs[0];p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2);p.alignment=WD_ALIGN_PARAGRAPH.LEFT if j==0 else WD_ALIGN_PARAGRAPH.CENTER;run=p.add_run(str(v));run.font.size=Pt(8.5);run.bold=i==0
    if i==0 or i==len(rows):
     tcPr=c._tc.get_or_add_tcPr(); borders=OxmlElement('w:tcBorders'); b=OxmlElement('w:bottom');b.set(qn('w:val'),'single');b.set(qn('w:sz'),'6');b.set(qn('w:color'),'65717C');borders.append(b);tcPr.append(borders)
    if i==0:
     shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'EDF1F5');c._tc.get_or_add_tcPr().append(shade)
  p=self.d.add_paragraph(note);p.paragraph_format.space_before=Pt(6);p.runs[0].font.size=Pt(8)
  if savecsv:
   with open(self.p/(code.replace(' ','_').replace('(','').replace(')','')+'.csv'),'w',newline='') as f:csv.writer(f).writerows([headers]+rows)
 def save(self,name):self.d.save(self.p/name)
P1d=out/P1;P2d=out/P2
b=Book(P1d,'Paper 1 | Main tables')
b.table('Table 1','Participant characteristics by clinical group',['Characteristic','General outpatients (n=84)','Psychiatric cases (n=84)'],characteristics(T1,'case',[0,1]),'Values are n (%) unless indicated. Group matching by age and sex. Adult characteristics are descriptive, not confounder-selection tests. Drug-use recode omitted because of unresolved conflicting source codes; alcohol recode omitted from this concise table, preserved in Stage 6.')
rows=[]
for dom in ['Any trauma']+names:
 a=T2[T2.domain==dom].set_index('case'); rows.append(['Any maltreatment / total CTQ score' if dom=='Any trauma' else dom,*[pp(a.loc[j]) for j in [0,1]],*[f'{num(a.loc[j,"median_score"])} ({num(a.loc[j,"q25"])}–{num(a.loc[j,"q75"])})' for j in [0,1]]])
b.table('Table 2','Maltreatment thresholds and CTQ-SF scores',['Domain','Controls n/N (%); 95% CI (%)','Cases n/N (%); 95% CI (%)','Controls median (IQR)','Cases median (IQR)'],rows,'Pointwise Wilson 95% confidence intervals for proportions. The first row summarises any of five threshold flags and the sum of the 25 substantive CTQ items; subsequent rows are domain scores (5–25). Study thresholds PA ≥9, EA ≥12, SA ≥8, PN ≥9, EN ≥14.',[1.65,1.5,1.5,1,1])
cr=pd.read_csv(s/'Archive/Paper1/tables/P1_T3_regression_current.csv').query('model == "Crude ML"').set_index('domain'); rows=[]
for r in T3.itertuples():
 c=cr.loc['Any trauma' if r.domain=='Any maltreatment' else r.domain];rows.append([r.domain,orci(c.OR,c.low95,c.high95),orci(r.aOR,r.lower95,r.upper95),fmtp(r.p),fmtp(r.BH_q)])
b.table('Table 3','Associations with psychiatric case status',['Exposure','Crude OR (95% CI)','aOR (95% CI)','p','BH q'],rows,'N=168 per model. Crude ordinary maximum-likelihood logistic ORs with Wald intervals; adjusted unconditional Firth models with age and sex adjustment, pointwise penalised profile-likelihood intervals and penalised likelihood-ratio p-values. Any maltreatment is primary; each domain fitted separately. BH correction across five secondary domain tests only. Exact q-values determine significance; — = not applicable.',[1.7,1.5,1.5,.85,.85])
rows=[]
for cat,levels in [('0',[0]),('1',[1]),('2–3',[2,3]),('4–5',[4,5])]:
 z=B[B.burden.isin(levels)].groupby('case').n.sum();r=BM[BM.burden_category==cat]; rows.append([cat,pct(z[0],84),pct(z[1],84),int(z.sum()),'1.00 (ref.)' if r.empty else orci(r.iloc[0].OR,r.iloc[0].low95,r.iloc[0].high95),'—' if r.empty else fmtp(r.iloc[0].p)])
b.table('Table 4','Cumulative maltreatment burden and psychiatric case status',['Domains','Controls n/N (%)','Cases n/N (%)','Total N','aOR (95% CI)','p'],rows,'Burden counts threshold-positive domains, not events. One categorical unconditional Firth model (N=168), adjusted for age and sex; pointwise penalised profile intervals and likelihood-ratio p-values. Zero domains is the reference. Secondary analysis; unadjusted pointwise p-values. Category-specific Mac package check pending; prior custom-R validation and Stage 7 Python refits agree.',[.7,1.25,1.25,.65,1.55,.9]);b.save('P1_Main_Tables.docx')
b=Book(P1d,'Paper 1 | Supplementary tables')
rows=[]
for dom in names:
 a=A[A.domain==dom].set_index('clinic');rows.append([dom,*[orci(a.loc[j,'alpha'],a.loc[j,'bootstrap_low'],a.loc[j,'bootstrap_high']) for j in ['All','Controls','Cases']]])
b.table('Table S1','Internal consistency of CTQ-SF domains',['Domain','All (n=168)','Controls (n=84)','Cases (n=84)'],rows,'Cronbach’s alpha (bootstrap 95% CI); negative lower limits are retained. Low physical-neglect reliability, especially in cases, is a measurement limitation. Source: Stage 6 reliability table; not a new bootstrap analysis.')
rows=[[r.domain,orci(r.aOR_separate,r.lower95_separate,r.upper95_separate),fmtp(r.p_separate),fmtp(r.BH_q_separate),orci(r.aOR_mutual,r.lower95_mutual,r.upper95_mutual),fmtp(r.p_mutual),fmtp(r.BH_q_mutual)] for r in M.itertuples()]
b.table('Table S2','Separate and mutually adjusted domain models',['Domain','Separate aOR (95% CI)','p','BH q','Mutual aOR (95% CI)','p','BH q'],rows,'All models adjust for age and sex (N=168). The mutually adjusted model contains all five binary domains simultaneously; exploratory, not causal. Penalised profile intervals and likelihood-ratio p-values; BH within each five-test family.',[1.25,1.45,.7,.7,1.45,.7,.7])
rows=[]
for r in prior.itertuples():rows.append([r.analysis,r.n,orci(r.OR,r.low95,r.high95),fmtp(r.p)])
for r in S.itertuples():rows.append([r.variable,r.n,orci(r.aOR,r.lower95,r.upper95),fmtp(r.p)])
b.table('Table S3','Sensitivity analyses',['Analysis','N','aOR (95% CI)','p'],rows,'Age- and sex-adjusted unconditional Firth models. Four-domain analyses are post-hoc and exclude physical neglect (PA, EA, SA, EN retained). Any-four counts: 55/84 controls and 80/84 cases. Exclusion of six controls with prior illness does not alter primary eligibility. Pointwise profile intervals and likelihood-ratio p-values.')
rows=[[r.contrast,r.n,orci(r.profile_OR,r.profile_low95,r.profile_high95),fmtp(r.profile_p)] for r in ref.iloc[5:].itertuples()]
b.table('Table S4','Exploratory continuous burden and total score models',['Contrast','N','aOR (95% CI)','p'],rows,'Separate age- and sex-adjusted Firth fits. Per additional threshold-positive domain (0–5); per 10-point increase in summed substantive CTQ score (25–125). Linear log-odds specification; not proof of a dose–response mechanism. NEW Python profile results: pending independent Mac logistf validation; do not cite as final until passed.')
rows=[]
for k in keys:
 a=C[C.domain1==k];rows.append([k,*[f'{int(a[(a.case==0)&(a.domain2==j)].n.iloc[0])}/{int(a[(a.case==1)&(a.domain2==j)].n.iloc[0])}' for j in keys]])
b.table('Table S5','Co-occurrence of maltreatment domains',['Domain']+keys,rows,'Each cell gives counts for controls / cases, respectively; denominators 84 per group. Diagonal = single-domain count; off-diagonal = joint threshold-positive count. PA physical abuse; EA emotional abuse; SA sexual abuse; PN physical neglect; EN emotional neglect.')
pats=E.pivot(index='pattern_PA_EA_SA_PN_EN',columns='case',values='n').fillna(0).astype(int);pats['total']=pats[0]+pats[1];pats=pats.sort_values('total',ascending=False,kind='stable');rows=[[k,pct(r[0],84),pct(r[1],84),int(r.total)] for k,r in pats.iterrows()]
b.table('Table S6','Exact maltreatment-domain combinations',['Pattern (PA EA SA PN EN)','Controls n/N (%)','Cases n/N (%)','Total n'],rows,'1 = threshold met; 0 = below threshold. All 22 observed exclusive combinations; each participant appears once. Leading zeros are significant. For CSV import, treat the pattern column as text.');b.save('P1_Supplementary_Tables.docx')
# P2 landscape for wide tables; 32 rows split across 2 pages without changing numbering.
b=Book(P2d,'Paper 2 | Main tables',True)
b.table('Table 1','Participant characteristics by maltreatment threshold status',['Characteristic','No domain meeting threshold (n=24)','At least one domain meeting threshold (n=144)'],characteristics(P21,'trauma',[0,1]),'Values n (%) unless indicated. Sample assembled as 84 psychiatric cases and 84 screen-negative general outpatient controls; outcome groups are not a representative population sample.',[2,1.2,1.2])
po=P[P.clinic=='Pooled'];
for part,chunk in enumerate([po.iloc[:16],po.iloc[16:]],1):
 rows=[[fl(r)+': '+r.category,int(r.below),int(r.met),int(r.N),f'{100*r.proportion:.1f} ({100*r.low95:.1f}–{100*r.high95:.1f})'] for r in chunk.itertuples()]
 b.table(f'Table 2 ({part})','Childhood circumstances and pooled maltreatment proportions'+(' (continued)' if part>1 else ''),['Factor and category','Below threshold','Met threshold','N','% (Wilson 95% CI)'],rows,'Any maltreatment defined using all five CTQ-SF domains. Three zero household sizes excluded for that factor only (N=165); all other factors N=168. Pooled estimates describe the recruited clinical sample.',[3.3,.8,.8,.7,1.6])
for part,chunk in enumerate([po.iloc[:16],po.iloc[16:]],1):
 rows=[]
 for r in chunk.itertuples():
  a=P[(P.factor==r.factor)&(P.category==r.category)].set_index('clinic');rows.append([fl(r)+': '+r.category,*[pct(a.loc[j,'met'],a.loc[j,'N']) for j in ['Controls','Cases','Pooled']]])
 b.table(f'Table 3 ({part})','Clinic-stratified maltreatment proportions'+(' (continued)' if part>1 else ''),['Factor and category','Controls n/N (%)','Cases n/N (%)','Pooled n/N (%)'],rows,'Descriptive, unadjusted proportions. Small denominators require caution. Household size: 83 controls, 82 cases; other factors: 84 per clinical group. No population prevalence inference.',[3.3,1.4,1.4,1.4])
rows=[[contrast(r),r.N_ref,r.N_category,r.n,orci(r.aOR,r.lower95,r.upper95),fmtp(r.p),fmtp(r.BH_q)] for r in F.itertuples()]
b.table('Table 4','Adjusted associations with any childhood maltreatment',['Category vs reference','Ref. N','Cat. N','Model N','aOR (95% CI)','p','BH q'],rows,'Separate category-versus-reference Firth models adjusted for age, sex and clinical group. Pointwise penalised profile-likelihood intervals and likelihood-ratio p-values; BH across 18 contrasts. Household-size contrasts include only the two levels being compared; N varies by contrast. Associations within the selected sample, not causal risks. Decisions use unrounded q-values (family structure q=0.050179789, not below 0.05).',[3.4,.65,.65,.65,1.55,.8,.85]);b.save('P2_Main_Tables.docx')
b=Book(P2d,'Paper 2 | Supplementary tables',True)
for i,dom in enumerate(names,1):
 q=G[G.domain==dom]; rows=[[contrast(r),r.n,orci(r.aOR,r.lower95,r.upper95),fmtp(r.p),fmtp(r.BH_q)] for r in q.itertuples()];b.table(f'Table S1 ({i})',f'Exploratory domain associations: {dom}',['Category vs reference','N','aOR (95% CI)','p','BH q'],rows,'Separate age-, sex- and clinical-group-adjusted Firth models; penalised profile intervals and likelihood-ratio p-values. BH across ALL 90 contrasts (not within each displayed domain). Pointwise intervals. Exploratory associations in the selected sample.',[3.5,.65,1.5,.85,.85])
rows=[[contrast(r),r.n,orci(r.aOR_five,r.lower95_five,r.upper95_five),fmtp(r.p_five),fmtp(r.BH_q_five),orci(r.aOR_four,r.lower95_four,r.upper95_four),fmtp(r.p_four),fmtp(r.BH_q_four)] for r in H.itertuples()]
b.table('Table S2','Sensitivity to excluding physical neglect',['Category vs reference','N','Five-domain aOR (95% CI)','p','BH q','Four-domain aOR (95% CI)','p','BH q'],rows,'Post-hoc four-domain definition excludes PN; same category contrasts and covariate adjustment as Table 4. BH applied separately to each 18-test family. Do not choose outcome based on significance. Very wide intervals reflect sparse information.',[3,.5,1.4,.68,.68,1.4,.68,.68]);b.save('P2_Supplementary_Tables.docx')
print(f'{len(checks)} assertions passed; four Word table collections and corresponding display CSVs written.')
