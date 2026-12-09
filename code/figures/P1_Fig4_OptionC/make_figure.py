from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

ROOT = Path(__file__).resolve().parent
D = pd.read_csv(ROOT/'figure_data.csv')
WINE, GREY, INK = '#87354C', '#606B78', '#222222'
# Solid pale wine fill, independent of display transparency.
FILL = '#E6D5DA'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
 'axes.labelsize':11,'axes.linewidth':.8,'pdf.fonttype':42,
 'svg.fonttype':'none','text.color':INK,'axes.labelcolor':INK,
 'xtick.color':INK,'ytick.color':INK,'savefig.facecolor':'white'})
fig, ax = plt.subplots(figsize=(6.6,4.6))
fig.subplots_adjust(left=.15,right=.96,bottom=.23,top=.94)
ax.set_yscale('log'); ax.set_ylim(.1,200); ax.set_xlim(-.48,3.76)
ax.yaxis.set_major_locator(FixedLocator([.1,1,10,100]))
ax.yaxis.set_major_formatter(FixedFormatter(['0.1','1','10','100']))
ax.yaxis.set_minor_locator(NullLocator())
ax.set_axisbelow(True); ax.yaxis.grid(True,color='#E6E9ED',lw=.7)
for i,r in D.iterrows():
    v=r.adjusted_OR
    if r.reference:
        ax.scatter(i,v,s=38,color=GREY,zorder=5)
        ax.annotate('1.00 (ref.)',(i,v),xytext=(9,7),textcoords='offset points',ha='left',va='bottom',color=GREY,fontsize=10)
        continue
    lo,hi=r.lower95,r.upper95
    # Rectangle endpoints are on the original OR scale, transformed by log axis.
    ax.add_patch(Rectangle((i-.16,lo),.32,hi-lo,facecolor=FILL,edgecolor=WINE,linewidth=1.05,zorder=2))
    ax.hlines(v,i-.20,i+.20,color=WINE,linewidth=2.0,zorder=4)
    ax.scatter(i,v,s=28,color=WINE,zorder=5)
    ax.annotate(f'{v:.2f}',(i+.20,v),xytext=(5,0),textcoords='offset points',ha='left',va='center',color=WINE,fontsize=10)
# Draw the null line above the fills but beneath the point estimates.
ax.axhline(1,color=GREY,ls=(0,(4,3)),lw=1.05,zorder=3)
ax.set_xticks(np.arange(len(D)),[f'{r.burden_category}\n(n = {r.category_n})' for r in D.itertuples()])
ax.set_xlabel('Number of maltreatment domains meeting threshold',labelpad=11)
ax.set_ylabel('Adjusted odds ratio (log scale)')
ax.spines[['top','right']].set_visible(False); ax.tick_params(length=3.5,pad=5)
for ext in ('pdf','svg','png','tiff'):
    kw={'dpi':600 if ext=='tiff' else 300}
    if ext=='tiff': kw['pil_kwargs']={'compression':'tiff_lzw'}
    fig.savefig(ROOT/f'P1_Fig4_floating_confidence_intervals.{ext}',**kw)
plt.close(fig)
