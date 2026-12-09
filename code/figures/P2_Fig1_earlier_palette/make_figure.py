from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from textwrap import fill
out=Path(__file__).resolve().parent
x=pd.read_csv(out/'validated_pooled_contrasts.csv')
navy='#183B65'; wine='#87354C'; ink='#222222'; grey='#606B78'; light='#B5BDC6'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'svg.fonttype':'none','axes.linewidth':.7,'savefig.facecolor':'white','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink})
fig=plt.figure(figsize=(11.3,8.0),facecolor='white')
# Label and value columns use identical y coordinates to plotting axis.
axl=fig.add_axes([.035,.14,.365,.72]); ax=fig.add_axes([.406,.14,.337,.72]); axr=fig.add_axes([.755,.14,.224,.72])
for a in [axl,ax,axr]: a.set_ylim(len(x)-.5,-.5)
for a in [axl,axr]: a.set_xlim(0,1); a.axis('off')
for i,r in enumerate(x.itertuples()):
 if i==0 or r.factor!=x.iloc[i-1].factor:
  if i>0:
   for a in [axl,ax,axr]: a.axhline(i-.5,color='#E3E7EB',lw=.65,zorder=0)
  axl.text(0,i,fill(r.label,31),ha='left',va='center',fontsize=8.7,fontweight='medium',linespacing=1.05)
 axl.text(.55,i,fill(r.comparison+' vs '+r.reference,27),ha='left',va='center',fontsize=8.1,color=grey,linespacing=1.05)
 ax.plot([r.ref_percent,r.comp_percent],[i,i],lw=1.7,color=light,zorder=2,solid_capstyle='round')
 ax.scatter(r.ref_percent,i,s=36,marker='o',facecolor=navy,edgecolor='white',lw=.55,zorder=3,clip_on=False)
 ax.scatter(r.comp_percent,i,s=35,marker='D',facecolor=wine,edgecolor='white',lw=.55,zorder=4,clip_on=False)
 axr.text(.18,i,f'{r.ref_met}/{r.ref_N}',ha='center',va='center',fontsize=9,color=navy)
 axr.text(.51,i,f'{r.comp_met}/{r.comp_N}',ha='center',va='center',fontsize=9,color=wine)
 axr.text(.86,i,f'{r.difference_pp:+.1f}',ha='center',va='center',fontsize=9,color=ink)
ax.set_xlim(50,101.5); ax.set_xticks([50,60,70,80,90,100]); ax.set_yticks([]); ax.spines[['top','right','left']].set_visible(False); ax.grid(axis='x',color='#E3E7EB',lw=.65,zorder=0); ax.tick_params(axis='x',length=3,pad=5)
ax.set_xlabel('Participants meeting ≥1 CTQ-SF domain threshold (%)',labelpad=10,fontsize=9.2)
for a, pos, txt in [(axl,0,'Childhood circumstance'),(axl,.55,'Comparison vs reference'),(axr,.18,'Ref.\nn/N'),(axr,.51,'Comp.\nn/N'),(axr,.86,'Difference\n(pp)')]:
 a.text(pos,1.016,txt,transform=a.transAxes,va='bottom',ha='left' if a==axl else 'center',fontweight='bold',fontsize=8.3,linespacing=1.1)
handles=[Line2D([],[],marker='o',color=navy,ls='none',markersize=6,label='Reference category'),Line2D([],[],marker='D',color=wine,ls='none',markersize=6,label='Comparison category')]
fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.56,.959),ncol=2,frameon=False,fontsize=9.5,handletextpad=.4,columnspacing=2.2)
fig.text(.035,.975,'Childhood circumstances and reported maltreatment',fontsize=13,fontweight='bold',va='top')
# title and legend on separate vertical bands
fig.legends[0].set_bbox_to_anchor((.59,.928))
fig.text(.035,.053,'Combined clinical sample (N = 168). Three invalid household-size values excluded for that factor only (N = 165).',fontsize=8,color=grey)
fig.text(.035,.030,'Differences are comparison minus reference (percentage points); lines connect category summaries, not paired observations.',fontsize=8,color=grey)
for ext in ['pdf','svg','png','tiff']:
 kw={'dpi':600,'pil_kwargs':{'compression':'tiff_lzw'}} if ext=='tiff' else {'dpi':300} if ext=='png' else {}
 fig.savefig(out/f'P2_Fig1_pooled_descriptive_contrasts.{ext}',**kw)
plt.close(fig)
