from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator

ROOT=Path(__file__).resolve().parent
D=pd.read_csv(ROOT/'exact_combinations.csv',dtype={'pattern':str})
keys=['PA','EA','SA','PN','EN']; names=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']
navy='#183B65'; wine='#87354C'; ink='#222222'; gray='#D7DCE2'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelsize':8.5,'axes.edgecolor':ink,'axes.linewidth':.7,'xtick.labelsize':7.5,'ytick.labelsize':7.5,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white','text.color':ink,'axes.labelcolor':ink})
fig=plt.figure(figsize=(7.55,4.7),facecolor='white')
gs=fig.add_gridspec(2,1,height_ratios=[2.15,1.25],left=.205,right=.985,top=.86,bottom=.15,hspace=.05)
ax=fig.add_subplot(gs[0]); mat=fig.add_subplot(gs[1],sharex=ax)
x=np.arange(len(D)); w=.36
for g,off,col in [('controls',-w/2,navy),('cases',w/2,wine)]:
    y=D[g+'_percent'].to_numpy(); n=D[g+'_n'].to_numpy()
    ax.bar(x+off,y,width=w,color=col,linewidth=0,zorder=3)
    for xx,yy,nn in zip(x+off,y,n):
        if nn: ax.text(xx,yy+.85,str(nn),ha='center',va='bottom',fontsize=6.1,color=col)
ax.set_xlim(-.6,len(D)-.4); ax.set_ylim(0,49);ax.set_yticks([0,10,20,30,40]);ax.set_ylabel('Participants (%)',labelpad=6)
ax.yaxis.grid(True,color='#E4E7EA',linewidth=.55,zorder=0)
ax.tick_params(axis='x',bottom=False,labelbottom=False);ax.tick_params(axis='y',length=3,width=.7)
for s in ['top','right']:ax.spines[s].set_visible(False)
fig.legend(handles=[Patch(facecolor=navy,label='General outpatient controls (n = 84)'),Patch(facecolor=wine,label='Psychiatric cases (n = 84)')],loc='upper center',bbox_to_anchor=(.59,.972),ncol=2,frameon=False,fontsize=8,handlelength=1.2,columnspacing=1.6)
fig.text(.205,.885,'Exact combinations, ranked by pooled frequency',fontsize=9,weight='medium')
for i in range(5):
    if i%2==0: mat.axhspan(i-.5,i+.5,color='#F3F5F7',zorder=0)
mat.scatter(np.tile(x,5),np.repeat(np.arange(5),len(D)),s=12,c=gray,edgecolors='none',zorder=2)
for j,row in D.iterrows():
    idx=np.flatnonzero(row[keys].astype(int).to_numpy())
    if len(idx):
        if len(idx)>1:mat.plot([j,j],[idx.min(),idx.max()],color=ink,lw=1.1,zorder=3)
        mat.scatter(np.repeat(j,len(idx)),idx,s=19,color=ink,edgecolors='none',zorder=4)
mat.set_ylim(4.5,-.5);mat.set_yticks(range(5),names);mat.tick_params(axis='y',length=0,pad=6);mat.set_xticks(x,[str(n) for n in D['rank']]);mat.tick_params(axis='x',length=0,pad=4,labelsize=7)
for s in mat.spines.values():s.set_visible(False)
mat.set_xlabel('Combination rank',labelpad=5)
fig.text(.205,.048,'Filled dots: domain meets threshold  |  Pale dots: below threshold  |  Rank 3: no domain meets threshold',fontsize=7.3,color='#4E5661')
fig.text(.205,.018,'Numbers above bars are participant counts; zero counts have no bar.',fontsize=7.3,color='#4E5661')
for ext,dpi in [('pdf',None),('svg',None),('png',300),('tiff',600)]:
    kwargs={'dpi':dpi} if dpi else {}
    if ext=='tiff':kwargs['pil_kwargs']={'compression':'tiff_lzw'}
    fig.savefig(ROOT/f'P1_FigS2_exact_combinations.{ext}',**kwargs)
plt.close(fig)
