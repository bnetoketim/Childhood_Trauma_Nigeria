from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT=Path(__file__).resolve().parent
D=pd.read_csv(ROOT/'validated_burden_counts.csv')
C=['#183B65','#87354C']
labels=['General outpatient controls','Psychiatric cases']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.labelsize':10,'axes.linewidth':0.8,'xtick.major.width':0.8,'ytick.major.width':0.8,'pdf.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white','text.color':'#222222','axes.labelcolor':'#222222','xtick.color':'#222222','ytick.color':'#222222'})

def save(fig,name):
    for ext in ['pdf','svg','png','tiff']:
        kw={'dpi':600 if ext=='tiff' else 300}
        if ext=='tiff': kw['pil_kwargs']={'compression':'tiff_lzw'}
        fig.savefig(ROOT/f'{name}.{ext}',**kw)
    plt.close(fig)

# A: discrete frequency distribution with Wilson intervals
fig,ax=plt.subplots(figsize=(7.2,4.05))
fig.subplots_adjust(left=.105,right=.98,bottom=.18,top=.83)
xs=np.arange(6); w=.32
for k in (0,1):
    g=D[D.case==k].sort_values('burden'); v=g.proportion.to_numpy()*100
    lo=g.low95.to_numpy()*100; hi=g.high95.to_numpy()*100
    xx=xs+(k-.5)*.36
    ax.bar(xx,v,width=w,color=C[k],label=labels[k],zorder=3)
    ax.errorbar(xx,v,yerr=[v-lo,hi-v],fmt='none',ecolor='#303030',elinewidth=.85,capsize=2.8,capthick=.85,zorder=4)
    for x,y,n in zip(xx,hi,g.n): ax.text(x,y+1.4,str(n),ha='center',va='bottom',fontsize=8,color=C[k])
ax.set(xlim=(-.53,5.53),ylim=(0,60),xticks=xs,yticks=np.arange(0,61,10),xlabel='Number of maltreatment domains meeting the study cut-off',ylabel='Participants (%)')
ax.spines[['top','right']].set_visible(False);ax.set_axisbelow(True);ax.yaxis.grid(True,color='#E8EAED',linewidth=.65)
ax.tick_params(axis='both',length=3.5,pad=4)
fig.legend(loc='upper center',bbox_to_anchor=(.53,.98),frameon=False,ncol=2,handlelength=1.4,columnspacing=2.0,fontsize=9)
fig.text(.98,.865,'Numbers above intervals = participants (n)',ha='right',va='center',fontsize=8,color='#606B78')
save(fig,'P1_Fig3_burden_distribution')

# B: mutually exclusive categories sum to 100% within each clinic
palette=['#E8EAEE','#C9D5E1','#A0B8CF','#7497B7','#456D97','#183B65']
fig,ax=plt.subplots(figsize=(7.2,2.95));fig.subplots_adjust(left=.25,right=.97,bottom=.24,top=.72)
for k in (0,1):
    g=D[D.case==k].sort_values('burden'); left=0.; yy=1-k
    for j,r in enumerate(g.itertuples()):
        v=r.proportion*100
        ax.barh(yy,v,left=left,height=.43,color=palette[j],edgecolor='white',linewidth=.7)
        if v>=7:
            ax.text(left+v/2,yy,f'{v:.1f}',ha='center',va='center',fontsize=8.5,color='white' if j>=4 else '#152A40',fontweight='medium')
        else:
            # the two case segments are very small; stagger labels outside the bar
            targetx=-.8 if j==0 else 8.0
            ax.annotate(f'{v:.1f}',xy=(left+v/2,yy-.22),xytext=(targetx,yy-.48),ha='center',va='top',fontsize=8,color='#222222',arrowprops={'arrowstyle':'-','color':'#606B78','lw':.7},annotation_clip=False)
        left+=v
ax.set(xlim=(0,100),ylim=(-.78,1.43),yticks=[1,0],yticklabels=['General outpatient\ncontrols (n = 84)','Psychiatric cases\n(n = 84)'],xticks=np.arange(0,101,20),xlabel='Participants (%)')
for t,col in zip(ax.get_yticklabels(),C): t.set_color(col);t.set_fontweight('medium')
ax.spines[['top','right','left']].set_visible(False);ax.tick_params(axis='y',length=0,pad=8);ax.tick_params(axis='x',length=3.5)
fig.legend(handles=[Patch(facecolor=palette[j],label=str(j)) for j in range(6)],loc='upper center',bbox_to_anchor=(.60,.985),ncol=6,title='Number of maltreatment domains meeting the study cut-off',frameon=False,handlelength=1.4,columnspacing=1.5,fontsize=9,title_fontsize=9)
save(fig,'P1_Fig3_alternative_stacked')
