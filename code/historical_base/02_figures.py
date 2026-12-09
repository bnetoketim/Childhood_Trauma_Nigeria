import pathlib,sys,numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm,LinearSegmentedColormap
from matplotlib.lines import Line2D
P=pathlib.Path(sys.argv[1]); T=P/'tables'; F=P/'figures'; D=pd.read_csv(P/'validation/analysis_input_reconstructed.csv'); F.mkdir(exist_ok=True)
navy='#183B65'; wine='#87354C'; grey='#606B78'; blue='#6FA6CF'; light='#E8EBEF'; colors=[navy,wine]; groups=['General outpatients','Psychiatric cases']; labels=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']; keys=['PA','EA','SA','PN','EN']; cuts=[9,12,8,9,14]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':10,'axes.titlesize':11,'pdf.fonttype':42,'axes.linewidth':.8,'xtick.major.width':.8,'ytick.major.width':.8,'legend.frameon':False,'figure.facecolor':'white','savefig.facecolor':'white'})
def save(fig,name):
 fig.savefig(F/(name+'.pdf'),bbox_inches='tight',pad_inches=.15);fig.savefig(F/(name+'.tiff'),dpi=600,bbox_inches='tight',pad_inches=.15,pil_kwargs={'compression':'tiff_lzw'});fig.savefig(F/(name+'.png'),dpi=150,bbox_inches='tight',pad_inches=.15);plt.close(fig)
def rd(n):return pd.read_csv(T/(n+'.csv'))
# Figure 1, proportion with Wilson limits
x=rd('P1_T2_domain_summary'); order=['Any trauma']+labels; fig,ax=plt.subplots(figsize=(8.0,4.4),layout='constrained'); y=np.arange(6)
for g in (0,1):
 d=x[x.case==g].set_index('domain').loc[order];p=d.proportion.to_numpy()*100; lo=d.low95.to_numpy()*100;hi=d.high95.to_numpy()*100
 ax.errorbar(p,y+(.14 if g==1 else -.14),xerr=[np.maximum(0,p-lo),np.maximum(0,hi-p)],fmt='o',ms=5.5,color=colors[g],capsize=2,label=groups[g],lw=1.3)
ax.set(yticks=y,yticklabels=order,xlim=(0,105),xlabel='Participants meeting threshold (%)');ax.invert_yaxis();ax.grid(axis='x',alpha=.18);ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),ncol=2);save(fig,'P1_Fig1_domain_proportions')
# Figure 2, bounded score distributions: deterministic horizontal jitter, median/IQR overlay
fig,axs=plt.subplots(2,3,figsize=(10,6.2),layout='constrained',sharey=True);rng=np.random.default_rng(42)
for j,(ax,k,l,c) in enumerate(zip(axs.flat,keys,labels,cuts)):
 for g in (0,1):
  vals=D.loc[D.case==g,k+'_score'].to_numpy(); xx=g+rng.uniform(-.23,.23,len(vals));ax.scatter(xx,vals,s=12,alpha=.55,color=colors[g],edgecolors='none',rasterized=False);q=np.quantile(vals,[.25,.5,.75]);ax.plot([g+.29,g+.29],[q[0],q[2]],color=colors[g],lw=2.4);ax.plot([g+.23,g+.35],[q[1],q[1]],color=colors[g],lw=2)
 ax.axhline(c,ls='--',lw=.8,color=grey);ax.set(xticks=[0,1],xticklabels=['Control','Case'],ylim=(4.4,25.6),xlim=(-.45,1.48),yticks=[5,10,15,20,25]);ax.set_title(chr(65+j)+'  '+l,loc='left',fontweight='bold');ax.set_ylabel('CTQ-SF score' if j in (0,3) else '')
axs.flat[-1].axis('off');axs.flat[-1].legend(handles=[Line2D([0],[0],marker='o',linestyle='none',color=navy,label='General outpatients'),Line2D([0],[0],marker='o',linestyle='none',color=wine,label='Psychiatric cases'),Line2D([0],[0],ls='--',color=grey,label='Study cut-off'),Line2D([0],[0],color=grey,lw=2,label='Median and IQR')],loc='center',fontsize=9);save(fig,'P1_Fig2_domain_scores')
# burden distribution
b=rd('P1_T4_burden_counts');fig,ax=plt.subplots(figsize=(7,4),layout='constrained');z=np.arange(6)
for g in (0,1):
 d=b[b.case==g].sort_values('burden'); p=d.proportion.to_numpy()*100;bars=ax.bar(z+(-.18 if g==0 else .18),p,.34,color=colors[g],label=groups[g]);ax.bar_label(bars,labels=[str(v) for v in d.n],padding=3,fontsize=9)
ax.set(xticks=z,xlabel='Number of domains meeting threshold',ylabel='Participants within clinic (%)',ylim=(0,53));ax.legend(loc='upper left');ax.grid(axis='y',alpha=.15);save(fig,'P1_Fig3_burden_distribution')
# ordered effect plot no connecting line to avoid implying interpolation
m=rd('P1_T4_burden_models');v=np.r_[1,m.OR];lo=np.r_[1,m.low95];hi=np.r_[1,m.high95];fig,ax=plt.subplots(figsize=(6.6,4.5),layout='constrained');ax.axhline(1,color=grey,ls='--',lw=1);ax.errorbar(np.arange(1,4),v[1:],yerr=[v[1:]-lo[1:],hi[1:]-v[1:]],fmt='o',color=wine,capsize=4,ms=7,lw=1.4);ax.scatter([0],[1],s=35,color=grey);ax.set(yscale='log',ylim=(.12,180),xticks=range(4),xticklabels=['0\n(n=24)','1\n(n=17)','2–3\n(n=39)','4–5\n(n=88)'],ylabel='Adjusted odds ratio (95% CI)',xlabel='Number of domains meeting threshold');ax.grid(axis='y',which='major',alpha=.15);save(fig,'P1_Fig4_burden_association')
# supplementary co-occurrence
co=rd('P1_S_cooccurrence');fig,axs=plt.subplots(1,2,figsize=(8.5,4),layout='constrained');cmap=LinearSegmentedColormap.from_list('n',['#FFFFFF',navy]);
for g,ax in enumerate(axs):
 d=co[co.case==g].pivot(index='domain1',columns='domain2',values='n').loc[keys,keys]; mat=d.to_numpy()/84*100;im=ax.imshow(mat,vmin=0,vmax=100,cmap=cmap);ax.set(xticks=range(5),yticks=range(5),xticklabels=keys,yticklabels=keys,title=groups[g]);
 for i in range(5):
  for j in range(5):ax.text(j,i,f'{mat[i,j]:.0f}',ha='center',va='center',color='white' if mat[i,j]>55 else '#222222',fontsize=10)
fig.colorbar(im,ax=axs,shrink=.7,label='Participants (%)');save(fig,'P1_FigS1_domain_cooccurrence')
# exact patterns: both group proportions per pattern + membership dots
pat=rd('P1_S_exact_patterns');pat['pattern_PA_EA_SA_PN_EN']=pat.pattern_PA_EA_SA_PN_EN.astype(str).str.zfill(5);w=pat.pivot(index='pattern_PA_EA_SA_PN_EN',columns='case',values='n').fillna(0);w=w.loc[w.sum(axis=1).sort_values(ascending=False).index];fig,(ax,bx)=plt.subplots(2,1,figsize=(max(8,len(w)*.35),5.3),gridspec_kw={'height_ratios':[2.2,1.1]},sharex=True,layout='constrained');z=np.arange(len(w));
for g in (0,1):ax.bar(z+(-.18 if g==0 else .18),w[g]/84*100,.34,color=colors[g],label=groups[g]);
ax.set_ylabel('Participants (%)');ax.legend();ax.grid(axis='y',alpha=.15)
for i,p in enumerate(w.index):
 active=np.flatnonzero(np.array(list(p))=='1');bx.scatter([i]*5,np.arange(5),s=14,color='#D4D8DD');
 if len(active):bx.plot([i,i],[active.min(),active.max()],color=grey,lw=1);bx.scatter([i]*len(active),active,s=22,color=navy)
bx.set(yticks=range(5),yticklabels=keys,xticks=[],ylim=(4.5,-.5));bx.spines[['bottom','left']].set_visible(False);save(fig,'P1_FigS2_exact_combinations')
# Paper2 descriptive selected comparison all 18: differences, actual categories + references; no tests
p=rd('P2_T4_factor_models');p=p[p.model=='Pooled crude'];fig,ax=plt.subplots(figsize=(9.2,7.7),layout='constrained');y=np.arange(len(p));
for i,r in enumerate(p.itertuples()):
 ax.plot([r.prop_ref*100,r.prop_category*100],[i,i],color='#B5BDC6',lw=1.3);ax.scatter(r.prop_ref*100,i,marker='o',s=35,color=navy,zorder=3);ax.scatter(r.prop_category*100,i,marker='D',s=29,color=wine,zorder=3)
ax.set(yticks=y,yticklabels=[f'{r.label}: {r.category} vs {r.reference}' for r in p.itertuples()],xlim=(50,103),xlabel='Participants meeting ≥1 trauma threshold (%)');ax.invert_yaxis();ax.grid(axis='x',alpha=.18);ax.legend(handles=[Line2D([],[],marker='o',ls='none',color=navy,label='Reference category'),Line2D([],[],marker='D',ls='none',color=wine,label='Comparison category')],loc='lower center',bbox_to_anchor=(.5,1.005),ncol=2);save(fig,'P2_Fig1_pooled_descriptive_contrasts')
# all categories clinic heatmap, numerator/denominator annotations, common colorbar
q=rd('P2_T2_T3_factor_proportions');pool=q[q.clinic=='Pooled'];mat=np.column_stack([q[q.clinic==g].proportion.to_numpy()*100 for g in ['Pooled','Controls','Cases']]);fig,ax=plt.subplots(figsize=(7.8,10.9),layout='constrained');im=ax.imshow(mat,vmin=0,vmax=100,cmap=cmap,aspect='auto');ax.set(xticks=range(3),xticklabels=['Combined sample','Controls','Cases'],yticks=range(len(pool)),yticklabels=[f'{r.label}: {r.category}' for r in pool.itertuples()]);
for j,g in enumerate(['Pooled','Controls','Cases']):
 for i,r in enumerate(q[q.clinic==g].itertuples()):ax.text(j,i,f'{r.met}/{r.N}',color='white' if mat[i,j]>57 else '#222222',ha='center',va='center',fontsize=9)
for i in range(1,len(pool)):
 if pool.iloc[i].factor!=pool.iloc[i-1].factor:ax.axhline(i-.5,color='white',lw=1.5)
ax.spines[['left','bottom']].set_visible(False);ax.tick_params(length=0);fig.colorbar(im,ax=ax,shrink=.65,label='Participants (%)');save(fig,'P2_Fig2_clinic_stratified_heatmap')
# domain association heatmap all 90 contrasts, color log2 odds ratio symmetric; BH marker
m=rd('P2_S_domain_exploratory');idx=m[['label','category','reference']].drop_duplicates();mat=np.array([m[m.label.eq(r.label)&m.category.eq(r.category)].set_index('domain').loc[labels,'OR'].to_numpy() for r in idx.itertuples()]);qv=np.array([m[m.label.eq(r.label)&m.category.eq(r.category)].set_index('domain').loc[labels,'BH_all_contrasts'].to_numpy() for r in idx.itertuples()]);zz=np.log2(mat);mx=np.ceil(np.nanmax(abs(zz)));cmap2=LinearSegmentedColormap.from_list('div',[navy,'#FFFFFF',wine]);fig,ax=plt.subplots(figsize=(9,7.5),layout='constrained');im=ax.imshow(zz,cmap=cmap2,norm=TwoSlopeNorm(vmin=-mx,vcenter=0,vmax=mx),aspect='auto');ax.set(xticks=range(5),xticklabels=keys,yticks=range(len(idx)),yticklabels=[f'{r.label}: {r.category} vs {r.reference}' for r in idx.itertuples()]);
for i in range(len(idx)):
 for j in range(5):ax.text(j,i,f'{mat[i,j]:.2f}'+('*' if qv[i,j]<.05 else ''),ha='center',va='center',fontsize=8,color='white' if abs(zz[i,j])>mx*.56 else '#222222')
ax.spines[['left','bottom']].set_visible(False);ax.tick_params(length=0);fig.colorbar(im,ax=ax,shrink=.7,label='log₂(odds ratio)');save(fig,'P2_FigS1_exploratory_domain_association')
