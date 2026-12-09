#!/usr/bin/env python3
"""Rebuild Figure 2 from the five sorted Prism CSVs. Requires numpy, pandas, scipy, matplotlib.
Usage: python make_figure.py [path/to/Okeke_Complete_Reanalysis/prism]
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import matplotlib.patheffects as pe

OUT=Path(__file__).resolve().parent
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else OUT/'score_data'
COL=['#183B65','#87354C']; FILL=['#D1D8E0','#E7D7DB']; GREY='#606B78'
DOM=[('PA','Physical abuse',9),('EA','Emotional abuse',12),('SA','Sexual abuse',8),('PN','Physical neglect',9),('EN','Emotional neglect',14)]
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelsize':9,'axes.titlesize':10,'axes.linewidth':.7,'xtick.labelsize':8,'ytick.labelsize':8,'pdf.fonttype':42,'ps.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white','text.color':'#222222','axes.labelcolor':'#222222','xtick.color':'#333333','ytick.color':'#333333'})

def panel(ax, k, title, cut, letter=None, single=False):
    df=pd.read_csv(SOURCE/f'P1_{k}_individual_scores.csv')
    assert list(df)==['Controls','Cases'] and df.shape==(84,2)
    ax.set_xlim(-.57,1.57); ax.set_ylim(4,26)
    ax.set_xticks([0,1],['Controls','Cases']); ax.set_yticks([5,10,15,20,25]); ax.tick_params(axis='both',length=3,width=.7,pad=3); ax.tick_params(axis='x',length=0,pad=5)
    for spine in ['top','right']: ax.spines[spine].set_visible(False)
    ax.set_axisbelow(True); ax.grid(axis='y',color='#E9EBEE',linewidth=.55)
    ax.axhline(cut,color=GREY,ls=(0,(4,3)),lw=.9,zorder=1.5)
    for j,c in enumerate(df):
        s=df[c].to_numpy(float); assert np.all((s>=5)&(s<=25)&(s==s.astype(int)))
        xx=j-.055
        ys=np.linspace(s.min(),s.max(),301); dens=gaussian_kde(s,bw_method='scott')(ys); w=.345*dens/dens.max()
        ax.fill_betweenx(ys,xx-w,xx+w,color=FILL[j],edgecolor=COL[j],linewidth=.85,zorder=2)
        # Horizontal-only beeswarm; ties stay on exact integer score. The maximum tie count is 33.
        for val,n in zip(*np.unique(s,return_counts=True)):
            dx=(np.arange(n)-(n-1)/2)*.023
            ax.scatter(xx+dx,np.repeat(val,n),s=1.45 if not single else 2.5,c=COL[j],edgecolors='none',alpha=.88,zorder=3,clip_on=False)
        q1,med,q3=np.quantile(s,[.25,.5,.75]); x=j+.39
        # Separate summary glyph, with a white keyline to keep it readable over the density.
        ln=ax.plot([x,x],[q1,q3],c='#252525',lw=1.25,zorder=4,solid_capstyle='round')[0]; ln.set_path_effects([pe.Stroke(linewidth=2.7,foreground='white'),pe.Normal()])
        ln=ax.plot([x-.055,x+.055],[med,med],c='#252525',lw=1.65,zorder=5,solid_capstyle='round')[0]; ln.set_path_effects([pe.Stroke(linewidth=3.0,foreground='white'),pe.Normal()])
    ax.set_title(title,loc='left',fontweight='semibold',pad=14)
    ax.text(1,1.012,f'Cut-off ≥{cut}',transform=ax.transAxes,ha='right',va='bottom',fontsize=7.4,color=GREY)
    if letter: ax.text(-.13,1.10,letter,transform=ax.transAxes,ha='left',va='bottom',fontweight='bold',fontsize=12)

def save(fig, stem):
    for ext in ['pdf','svg','png','tiff']:
        kw={'dpi':600,'pil_kwargs':{'compression':'tiff_lzw'}} if ext=='tiff' else ({'dpi':300} if ext=='png' else {})
        fig.savefig(OUT/f'{stem}.{ext}',**kw)
    plt.close(fig)

def legend(fig,y):
    handles=[Patch(facecolor=FILL[0],edgecolor=COL[0],label='General outpatients (n = 84)'),Patch(facecolor=FILL[1],edgecolor=COL[1],label='Psychiatric cases (n = 84)'),Line2D([0],[0],color=GREY,ls=(0,(4,3)),lw=1,label='Study cut-off'),Line2D([0],[0],color='#252525',marker='_',markersize=7,lw=1.2,label='Median and IQR')]
    fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,y),ncol=2,frameon=False,fontsize=8.1,handlelength=1.6,columnspacing=2.0,labelspacing=.6)

fig=plt.figure(figsize=(7.25,6.0)); gs=fig.add_gridspec(2,6,left=.115,right=.973,bottom=.09,top=.835,wspace=.94,hspace=.52)
for i,(k,t,c) in enumerate(DOM):
    ax=fig.add_subplot(gs[0,i*2:i*2+2] if i<3 else gs[1,1+(i-3)*2:3+(i-3)*2]);panel(ax,k,t,c,chr(65+i))
fig.text(.024,.46,'CTQ-SF domain score',rotation=90,va='center',ha='center',fontsize=10)
legend(fig,.985); save(fig,'P1_Fig2_CTQ_domain_violins')
fig,ax=plt.subplots(figsize=(3.75,3.65));fig.subplots_adjust(left=.17,right=.96,bottom=.14,top=.755);panel(ax,*DOM[0],single=True);ax.set_ylabel('CTQ-SF domain score');legend(fig,.995);save(fig,'P1_Fig2A_physical_abuse')
