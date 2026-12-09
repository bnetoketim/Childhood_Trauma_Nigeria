from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.cm import ScalarMappable

root=Path(__file__).resolve().parent
D=pd.read_csv(root/'validated_clinic_proportions.csv')
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':False})
fig=plt.figure(figsize=(7.35,10.25),facecolor='white')
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,7.35); ax.set_ylim(10.25,0); ax.axis('off')
ink='#222222'; muted='#4B5563'; navy='#183B65'
cmap=LinearSegmentedColormap.from_list('sequential',['#F4F2EE','#D4DFE8','#96B3CB','#517B9F','#183B65'])
norm=Normalize(40,100)
clinics=['Pooled','Psychiatric cases','General outpatients']
starts=[3.58,4.75,5.92]; cw=1.10; left=.24; catx=2.30; right=7.02
ax.text(left,.25,'Clinic-stratified childhood maltreatment',fontsize=14,weight='bold',color=ink,va='top')
ax.text(left,.56,'Participants meeting at least one CTQ-SF domain threshold',fontsize=8.7,color=muted,va='top')
ax.text(left,1.04,'Childhood circumstance',fontsize=8.2,weight='bold',color=ink,va='center')
ax.text(catx,1.04,'Category',fontsize=8.2,weight='bold',color=ink,va='center')
for x,title,sub in zip(starts,['Pooled','Psychiatric\ncases','General\noutpatients'],['144/168','82/84','62/84']):
    ax.text(x+cw/2,.91,title,fontsize=8.3,weight='bold',ha='center',va='center',linespacing=1.05,color=ink)
    ax.text(x+cw/2,1.16,sub,fontsize=7.2,ha='center',va='center',color=muted)
ax.plot([left,right],[1.28,1.28],color='#AAB5C1',lw=.75)
wraps={'Child with special needs in family':'Child with special needs\nin family','Caregiver childhood maltreatment':'Caregiver childhood\nmaltreatment','Parental excessive alcohol/drug use':'Parental excessive\nalcohol/drug use','Parental belief in spirit possession':'Parental belief in\nspirit possession','Childhood household financial hardship':'Childhood household\nfinancial hardship','Community/church/NGO support':'Community/church/NGO\nsupport'}
row_h=.230; gap=.028;y=1.33
for j,(f,g) in enumerate(D.groupby('factor',sort=False)):
    cats=g[['label','category','category_code']].drop_duplicates().sort_values('category_code')
    start=y; n=len(cats)
    if j%2==1: ax.add_patch(Rectangle((left,start),3.28,n*row_h,facecolor='#F7F8FA',edgecolor='none'))
    label=cats.iloc[0].label
    ax.text(left+.04,start+n*row_h/2,wraps.get(label,label),fontsize=8.1,weight='medium',ha='left',va='center',linespacing=1.13,color=ink)
    for c in cats.category:
        ax.text(catx,y+row_h/2,c,fontsize=7.7,va='center',ha='left',color=ink)
        for x,clinic in zip(starts,clinics):
            a=g[(g.category==c)&(g.clinic==clinic)].iloc[0]
            v=a.percent; rgb=cmap(norm(v)); lum=sum(w*(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4) for w,t in zip([.2126,.7152,.0722],rgb[:3])); tc='white' if lum<.215 else '#161D25'
            ax.add_patch(Rectangle((x,y+.014),cw,row_h-.028,facecolor=rgb,edgecolor='none'))
            ax.text(x+cw/2,y+.066,f'{a.met}/{a.N}'+('†' if a.N<10 else ''),ha='center',va='center',fontsize=6.8,color=tc)
            ax.text(x+cw/2,y+.164,f'{v:.1f}%',ha='center',va='center',fontsize=8.0,weight='semibold',color=tc)
        y+=row_h
    ax.plot([left,right],[y+gap/2,y+gap/2],color='#CED5DD',lw=.5)
    y+=gap
ax.plot([3.48,3.48],[1.28,y-gap/2],color='#D2D8DF',lw=.6)
# footer, scale shown explicitly as observed range
ax.text(left,y+.13,'† Category denominator <10; interpret these proportions cautiously.',fontsize=7.1,color=muted,va='top')
ax.text(left,y+.30,'Household size: three recorded zeros excluded (pooled N = 165).',fontsize=7.1,color=muted,va='top')
ax.text(left,y+.47,'Unadjusted sample proportions; not population prevalence estimates.',fontsize=7.1,color=muted,va='top')
cax=fig.add_axes([4.48/7.35,(10.25-(y+.30))/10.25,2.54/7.35,.105/10.25]); sm=ScalarMappable(norm=norm,cmap=cmap); sm.set_array([])
cb=fig.colorbar(sm,cax=cax,orientation='horizontal',ticks=[40,60,80,100]); cb.ax.tick_params(labelsize=7,length=2,pad=2,color=muted,labelcolor=ink);cb.outline.set_visible(False);cb.set_label('Meeting threshold (%)',fontsize=7.5,labelpad=2,color=ink)
for ext in ['pdf','svg','png','tiff']:
    kw={'dpi':600 if ext=='tiff' else 300,'facecolor':'white'}
    if ext=='tiff': kw['pil_kwargs']={'compression':'tiff_lzw'}
    fig.savefig(root/f'P2_Fig2_clinic_stratified_heatmap.{ext}',**kw)
plt.close(fig)
