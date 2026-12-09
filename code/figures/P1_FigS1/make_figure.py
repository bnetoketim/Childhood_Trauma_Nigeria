from pathlib import Path
import numpy as np, pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
ROOT=Path(__file__).resolve().parent
co=pd.read_csv(ROOT/'cooccurrence_counts_and_percent.csv'); keys=['PA','EA','SA','PN','EN']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.linewidth':.8,'pdf.fonttype':42,'svg.fonttype':'none','text.color':'#222222','xtick.color':'#222222','ytick.color':'#222222','savefig.facecolor':'white'})
cmap=LinearSegmentedColormap.from_list('cooccurrence',['#F7FAFD','#A9C3DB','#183B65'])
fig,axs=plt.subplots(1,2,figsize=(7.7,4.35)); fig.subplots_adjust(left=.08,right=.88,bottom=.19,top=.84,wspace=.27)
for g,ax in enumerate(axs):
 counts=co[co.case.eq(g)].pivot(index='domain1',columns='domain2',values='n').loc[keys,keys].to_numpy(); mat=100*counts/84
 im=ax.imshow(mat,vmin=0,vmax=100,cmap=cmap,aspect='equal',interpolation='nearest'); ax.set_xticks(range(5),keys); ax.set_yticks(range(5),keys); ax.tick_params(length=0,pad=6)
 ax.set_xticks(np.arange(-.5,5,1),minor=True);ax.set_yticks(np.arange(-.5,5,1),minor=True);ax.grid(which='minor',color='white',lw=1.1);ax.tick_params(which='minor',length=0)
 for i in range(5):
  for j in range(5):
   rgba=cmap(mat[i,j]/100); lum=.2126*rgba[0]+.7152*rgba[1]+.0722*rgba[2]; col='white' if lum<.49 else '#142638'
   ax.text(j,i-.1,f'{mat[i,j]:.1f}%',ha='center',va='center',fontsize=9,color=col,fontweight='medium'); ax.text(j,i+.19,f'({counts[i,j]})',ha='center',va='center',fontsize=7.4,color=col)
 for s in ax.spines.values():s.set_visible(False)
 ax.set_title(['General outpatient controls','Psychiatric cases'][g]+'\n(n = 84)',fontsize=10.5,pad=12,color='#183B65' if g==0 else '#87354C'); ax.text(-.12,1.13,'AB'[g],transform=ax.transAxes,fontweight='bold',fontsize=13)
cax=fig.add_axes([.90,.26,.018,.52]);cb=fig.colorbar(im,cax=cax,ticks=[0,25,50,75,100]);cb.set_label('Participants (%)',fontsize=9,labelpad=5);cb.ax.tick_params(labelsize=8,length=2);cb.outline.set_visible(False)
fig.text(.08,.125,'PA, physical abuse; EA, emotional abuse; SA, sexual abuse;',fontsize=8.4)
fig.text(.08,.085,'PN, physical neglect; EN, emotional neglect. Cell values: % (n).',fontsize=8.4)
for ext in ('pdf','svg','png','tiff'):
 kw={'dpi':600 if ext=='tiff' else 300}
 if ext=='tiff': kw['pil_kwargs']={'compression':'tiff_lzw'}
 fig.savefig(ROOT/f'P1_FigS1_domain_cooccurrence.{ext}',**kw)
plt.close(fig)
