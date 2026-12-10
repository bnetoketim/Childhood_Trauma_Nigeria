from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import matplotlib.patheffects as pe

root=Path(__file__).resolve().parent
with (root/'validated_domain_summary.csv').open() as f:
    rows=list(csv.DictReader(f))
domains=['Any trauma','Physical abuse','Emotional abuse','Sexual abuse','Physical neglect','Emotional neglect']
lookup={(int(r['case']),r['domain']):r for r in rows}
assert len(lookup)==12 and all(int(r['N'])==84 for r in rows)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','axes.linewidth':0.8,'text.color':'#222222','axes.labelcolor':'#222222','xtick.color':'#222222','ytick.color':'#222222'})
fig,ax=plt.subplots(figsize=(7.3,4.9),facecolor='white')
fig.subplots_adjust(left=.255,right=.965,bottom=.13,top=.83)
colors=['#183B65','#87354C']
labels=['General outpatients (n = 84)','Psychiatric cases (n = 84)']
y=np.arange(6)*1.02
for g in (0,1):
    data=[lookup[g,d] for d in domains]
    p,lo,hi=[np.array([float(r[k])*100 for r in data]) for k in ('proportion','low95','high95')]
    assert np.all(lo<=p) and np.all(p<=hi)
    yy=y+(-.18 if g==0 else .18)
    ax.barh(yy,p,height=.30,color=colors[g],edgecolor='none',zorder=3)
    # Both absolute CI endpoints, directly from the validated R table.
    eb=ax.errorbar(p,yy,xerr=[p-lo,hi-p],fmt='none',ecolor='#4B4B4B',elinewidth=1.05,capsize=3,capthick=1.05,zorder=4)
    for art in [*eb[1],*eb[2]]:
        art.set_path_effects([pe.Stroke(linewidth=2.1,foreground='white'),pe.Normal()])
    for a,b,c in zip(hi,yy,p):
        ax.text(a+1.55,b,f'{c:.1f}',ha='left',va='center',fontsize=9.5,color='#222222')
ax.set_yticks(y,domains)
ax.set_ylim(y[-1]+.55,-.55)
ax.set_xlim(0,112)
ax.set_xticks(np.arange(0,101,20))
ax.set_xlabel('Participants meeting threshold (%)',labelpad=9)
ax.set_axisbelow(True)
ax.grid(axis='x',color='#E6E6E6',linewidth=.7)
ax.tick_params(axis='y',length=0,pad=8)
ax.tick_params(axis='x',length=3,pad=4,width=.8)
ax.spines[['top','right']].set_visible(False)
fig.text(.5,.95,'Childhood trauma among psychiatric cases and controls',ha='center',va='center',fontsize=12.1,weight='semibold')
fig.legend([Patch(facecolor=c,edgecolor='none') for c in colors],labels,loc='upper center',bbox_to_anchor=(.5,.91),ncol=2,frameon=False,fontsize=9.2,handlelength=1.15,columnspacing=1.5)
base=root/'P1_Fig1_horizontal_grouped_bars'
for ext in ('pdf','svg','png','tiff'):
    kwargs={'dpi':600 if ext=='tiff' else 240} if ext in ('tiff','png') else {}
    if ext=='tiff': kwargs['pil_kwargs']={'compression':'tiff_lzw'}
    fig.savefig(base.with_suffix('.'+ext),facecolor='white',**kwargs)
plt.close(fig)
