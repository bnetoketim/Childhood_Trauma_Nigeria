"""Reconstructed Option E dumbbell layout from the approved figure; read validated aggregates."""
from pathlib import Path
from textwrap import fill
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parent
D = pd.read_csv(root / 'validated_pooled_contrasts.csv')
assert len(D) == 18 and D.factor.nunique() == 14
assert np.allclose(D.ref_percent, 100 * D.ref_met / D.ref_N)
assert np.allclose(D.comp_percent, 100 * D.comp_met / D.comp_N)
assert np.allclose(D.difference_pp, D.comp_percent-D.ref_percent)
teal, orange, ink, muted, line, stripe, grid = '#018571', '#D55E00', '#222222', '#5E6875', '#AEB7C1', '#F6F8FA', '#D0D7DE'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'svg.fonttype':'none','axes.linewidth':.7,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink})
# Reference page dimensions and axis bands in points, measured from approved PDF.
W, H = 853.632, 601.468
fig = plt.figure(figsize=(W/72,H/72), facecolor='white')
def band(x0,x1):
    return fig.add_axes([x0/W,1-525.52/H,(x1-x0)/W,(525.52-79.70)/H])
labels, comp, ax, values = [band(a,b) for a,b in [(7.2,185.76),(185.76,346.46),(346.46,641.09),(650.0,846.43)]]
for a in (labels,comp,ax,values): a.set_ylim(len(D)-.5,-.5)
for a in (labels,comp,values): a.set_xlim(0,1); a.axis('off')
for j,(_,g) in enumerate(D.groupby('factor',sort=False)):
    lo,hi=g.index[0]-.5,g.index[-1]+.5
    if j%2:
        for a in (labels,comp,values): a.axhspan(lo,hi,color=stripe,lw=0,zorder=0)
    if j:
        for a in (labels,comp,ax,values): a.axhline(lo,color=grid,lw=.65,zorder=1)
for i,r in enumerate(D.itertuples()):
    if i==0 or r.factor!=D.iloc[i-1].factor:
        label = 'Childhood household\nfinancial hardship' if r.label == 'Childhood household financial hardship' else fill(r.label,29)
        labels.text(0,i,label,va='center',fontsize=10.2,linespacing=1.0)
    comp.text(0,i,fill(r.comparison+' vs '+r.reference,24),va='center',fontsize=9.6,color=muted,linespacing=1.0)
    ax.plot([r.ref_percent,r.comp_percent],[i,i],color=line,lw=1.8,zorder=2)
    ax.scatter(r.ref_percent,i,s=36,marker='o',color=teal,edgecolor='white',lw=.55,zorder=3,clip_on=False)
    ax.scatter(r.comp_percent,i,s=35,marker='D',color=orange,edgecolor='white',lw=.55,zorder=4,clip_on=False)
    for x,t,c in [(0.16,f'{r.ref_met}/{r.ref_N}',teal),(.48,f'{r.comp_met}/{r.comp_N}',orange),(.82,f'{r.difference_pp:+.1f}',ink)]:
        values.text(x,i,t,ha='center',va='center',fontsize=10,color=c)
ax.set_xlim(50,101.5); ax.set_xticks([50,60,70,80,90,100]); ax.set_yticks([])
ax.spines[['top','right','left']].set_visible(False); ax.grid(axis='x',color=grid,lw=.65,zorder=0); ax.tick_params(axis='x',length=3,pad=3)
ax.set_xlabel('Participants meeting ≥1 CTQ-SF domain threshold (%)',labelpad=7,fontsize=11)
for a,pos,t in [(labels,0,'Childhood circumstance'),(comp,0,'Comparison vs reference'),(values,.16,'Ref.\n n/N'),(values,.48,'Comp.\n n/N'),(values,.82,'Difference\n(pp)')]:
    a.text(pos,1.022,t,transform=a.transAxes,ha='left' if a in (labels,comp) else 'center',va='bottom',weight='bold',fontsize=10,linespacing=1.0)
fig.text(7.2/W,1-7.2/H,'Childhood circumstances and reported maltreatment',va='top',fontsize=18,weight='bold')
handles=[Line2D([],[],marker='o',color=teal,ls='none',markersize=6,label='Reference category'),Line2D([],[],marker='D',color=orange,ls='none',markersize=6,label='Comparison category')]
fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.605,.936),ncol=2,frameon=False,fontsize=10,handletextpad=.4,columnspacing=2.2)
fig.text(7.2/W,1-578.15/H,'Combined clinical sample (N = 168). Three invalid household-size values excluded for that factor only (N = 165).',fontsize=9.1,color=muted)
fig.text(7.2/W,1-592.39/H,'Differences are comparison minus reference (percentage points); lines connect category summaries, not paired observations.',fontsize=9.1,color=muted)
for ext in ['pdf','svg','png','tiff']:
    kw={'dpi':600,'pil_kwargs':{'compression':'tiff_lzw'}} if ext=='tiff' else {'dpi':300} if ext=='png' else {}
    fig.savefig(root/f'P2_Fig1_pooled_descriptive_contrasts_optionE.{ext}',**kw)
plt.close(fig)
