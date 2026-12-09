from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable, get_cmap
from matplotlib import rcParams

# ---------------------------------------------------------------------
# Shared style: Option E (teal & burnt orange, lajolla reversed)
# ---------------------------------------------------------------------
TEAL = '#018571'     # teal
BURNT_ORANGE = '#D55E00'      # burnt orange
INK = '#222222'
MUTED = '#5E6875'
LIGHT = '#E9EDF2'
GRID = '#D0D7DE'
ROWALT = '#F6F8FA'
REFGREY = '#7A8793'
rcParams.update({
    'font.family': 'DejaVu Sans',
    'pdf.fonttype': 42,
    'ps.fonttype': 42,
    'svg.fonttype': 'none',
    'axes.unicode_minus': False,
    'figure.facecolor': 'white',
    'savefig.facecolor': 'white',
})

outdir = Path(__file__).resolve().parent
d=pd.read_csv(outdir/'figure_data_R_logistf.csv')
keys=['factor','label','category','reference']
rows=d[keys+['n']].drop_duplicates().reset_index(drop=True)
domains=['Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']
fig=plt.figure(figsize=(8.35,10.55),facecolor='white')
ax=fig.add_axes([.045,.117,.916,.788]); ax.set_xlim(0,8.0); ax.set_ylim(18.15,-1.05); ax.axis('off')
fig.text(.046,.969,'Childhood circumstances and maltreatment domains',fontsize=14.7,weight='bold',color=INK,va='top')
fig.text(.046,.939,'Age-, sex- and clinic-adjusted associations  |  18 contrasts × 5 outcomes',fontsize=9.1,color=MUTED,va='top')
start=2.65; cw=1.065
ax.text(.03,-.55,'Childhood factor / contrast',fontsize=8.0,weight='bold',color=INK,va='center')
ax.text(2.40,-.55,'N',fontsize=8.2,weight='bold',ha='center',va='center',color=INK)
for j,dom in enumerate(domains):
    a,b=dom.split(' ')
    ax.text(start+(j+.5)*cw,-.55,a+'\n'+b,ha='center',va='center',fontsize=8.2,weight='bold',color=INK,linespacing=1.12)
ax.plot([0,7.99],[0,0],color=INK,lw=.8)
last=None; group=-1
for i,r in rows.iterrows():
    new=r.factor!=last
    if new: group+=1
    if group%2==1: ax.add_patch(Rectangle((0,i),7.99,1,facecolor='#F3F6F9',edgecolor='none',zorder=0))
    if new and i>0: ax.plot([0,7.99],[i,i],color=GRID,lw=.55,zorder=1)
    if new:
        ax.text(.03,i+.25,r.label,fontsize=7.35,weight='bold',color=INK,va='center')
    ax.text(.08,i+(.69 if new else .50),f'{r.category} vs {r.reference}',fontsize=7.0,color=MUTED,va='center')
    ax.text(2.40,i+.5,str(r.n),fontsize=7.4,color=INK,ha='center',va='center')
    for j,dom in enumerate(domains):
        rec=d[(d.factor==r.factor)&(d.category==r.category)&(d.reference==r.reference)&(d.domain==dom)].iloc[0]
        x=start+j*cw; v=rec.OR; sig=rec.BH_all_contrasts<.05
        area=25*abs(np.log2(v)); col=BURNT_ORANGE if v>1 else TEAL
        ax.scatter(x+.19,i+.49,s=area,c=col,edgecolors='none',zorder=3)
        if sig:
            ax.scatter(x+.19,i+.49,s=(np.sqrt(area)+4.5)**2,facecolors='none',edgecolors=INK,linewidths=.7,zorder=4)
        ax.text(x+.37,i+.32,f'{v:.2f}',ha='left',va='center',fontsize=8.15,weight='bold' if sig else 'normal',color=INK)
        ax.text(x+.37,i+.70,f'{rec.low95:.2f}–{rec.high95:.2f}',ha='left',va='center',fontsize=6.9,color=MUTED)
    last=r.factor
ax.plot([0,7.99],[18,18],color=INK,lw=.7)
ax.plot([2.59,2.59],[0,18],color=GRID,lw=.7)
for j in range(1,5): ax.plot([start+j*cw-.03]*2,[0,18],color=GRID,lw=.35)
leg=fig.add_axes([.048,.063,.91,.045]); leg.set_xlim(0,8);leg.set_ylim(0,1);leg.axis('off')
leg.text(0,.84,'Direction',fontsize=7.5,weight='bold',color=INK,va='center')
for x,c,t in [(0.15,TEAL,'aOR < 1'),(1.13,BURNT_ORANGE,'aOR > 1')]:
    leg.scatter(x,.29,s=35,c=c,edgecolors='none');leg.text(x+.16,.29,t,va='center',fontsize=7.3,color=INK)
leg.text(2.45,.84,'Magnitude  |log₂(aOR)|',fontsize=7.5,weight='bold',color=INK,va='center')
for x,v in [(2.65,2),(3.48,4),(4.31,8)]:
    leg.scatter(x,.29,s=25*np.log2(v),color=MUTED,edgecolors='none');leg.text(x+.17,.29,f'{v}×',va='center',fontsize=7.3,color=INK)
leg.text(5.35,.84,'Multiplicity',fontsize=7.5,weight='bold',color=INK,va='center')
leg.scatter(5.51,.29,s=50,c=BURNT_ORANGE,edgecolors='none');leg.scatter(5.51,.29,s=(np.sqrt(50)+4.5)**2,facecolors='none',edgecolors=INK,linewidths=.7);leg.text(5.75,.29,'BH q < 0.05',va='center',fontsize=7.3,color=INK)
fig.text(.048,.042,'Numbers: adjusted odds ratio (aOR) and 95% penalised profile-likelihood CI below; N = contrast-specific sample size.',fontsize=7.3,color=MUTED,va='top')
fig.text(.048,.026,'Separate Firth models; BH correction across 90 contrasts. Exploratory associations in the recruited clinical sample.',fontsize=7.3,color=MUTED,va='top')
for ext in ['png','pdf','tiff']:
    fp = outdir/f'P2_FigS1_adjusted_domain_associations_optionE_profile.{ext}'
    if ext=='png':
        fig.savefig(fp, dpi=300)
    elif ext=='tiff':
        fig.savefig(fp, dpi=600, pil_kwargs={'compression':'tiff_lzw'})
    else:
        fig.savefig(fp)
plt.close(fig)

