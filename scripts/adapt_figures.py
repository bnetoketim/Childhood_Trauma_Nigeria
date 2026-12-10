"""Candidate final-layout adaptations; archived sources are never modified."""
def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Unexpected source text: {old!r}')
    return text.replace(old, new)


def p1_fig1(text):
    # Match selected title-free artwork, with unchanged domain order and R intervals.
    text = replace_once(text, 'figsize=(7.3,4.9)', 'figsize=(544.078125/72,338.877899/72)')
    text = replace_once(text, 'fig.subplots_adjust(left=.255,right=.965,bottom=.13,top=.83)',
                        'fig.subplots_adjust(left=102.80/544.078125,right=530.13/544.078125,bottom=1-299.89/338.877899,top=1-31.74/338.877899)')
    text = replace_once(text, "labels=['General outpatients (n = 84)','Psychiatric cases (n = 84)']", "labels=['General outpatient controls','Psychiatric cases']")
    text = replace_once(text, 'height=.30', 'height=.316')
    text = replace_once(text, 'ax.set_xlim(0,112)', 'ax.set_xlim(0,101)')
    text = replace_once(text, 'ax.set_ylim(y[-1]+.55,-.55)', 'ax.set_ylim(y[-1]+.63,-.63)')
    text = replace_once(text, "600 if ext=='tiff' else 240", "600 if ext=='tiff' else 300")
    text = replace_once(text, "    for art in [*eb[1],*eb[2]]:\n        art.set_path_effects([pe.Stroke(linewidth=2.1,foreground='white'),pe.Normal()])\n    for a,b,c in zip(hi,yy,p):\n        ax.text(a+1.55,b,f'{c:.1f}',ha='left',va='center',fontsize=9.5,color='#222222')\n", '')
    text = replace_once(text, "ecolor='#4B4B4B',elinewidth=1.05,capsize=3,capthick=1.05", "ecolor='#333333',elinewidth=.8,capsize=2,capthick=.8")
    text = replace_once(text, "fig.text(.5,.95,'Childhood trauma among psychiatric cases and controls',ha='center',va='center',fontsize=12.1,weight='semibold')\n", '')
    text = replace_once(text, "bbox_to_anchor=(.5,.91)", "bbox_to_anchor=(.575,.99)")
    text = replace_once(text, 'handlelength=1.15', 'handlelength=2.0')
    text = replace_once(text, 'fontsize=9.2', 'fontsize=9')
    text = replace_once(text, 'P1_Fig1_horizontal_grouped_bars', 'P1_Fig1_horizontal_bars_recreated')
    return text


def p1_trauma_labels(text):
    if 'maltreatment domains' not in text:
        raise ValueError('Expected original axis wording missing')
    return text.replace('maltreatment domains', 'trauma domains')


def p2_fig2(text):
    # Layout from the original heatmap; exact selected colour-map family, not a hand-made approximation.
    text = replace_once(text, "D=pd.read_csv(root/'validated_clinic_proportions.csv')", "D=pd.read_csv(root/'validated_clinic_proportions.csv')\nassert len(D)==96 and D.factor.nunique()==14 and D.clinic.value_counts().eq(32).all()\nassert np.allclose(D.percent,100*D.met/D.N) and (D.met+D.below==D.N).all()\nfor _,g in D.groupby(['factor','category']):\n    pool=g[g.clinic=='Pooled'].iloc[0]; other=g[g.clinic!='Pooled']\n    assert len(other)==2 and pool.met==other.met.sum() and pool.N==other.N.sum()")
    text = replace_once(text, 'from matplotlib.cm import ScalarMappable', 'from matplotlib.cm import ScalarMappable\nfrom cmcrameri import cm as cmc')
    text = replace_once(text, "cmap=LinearSegmentedColormap.from_list('sequential',['#F4F2EE','#D4DFE8','#96B3CB','#517B9F','#183B65'])", 'cmap=cmc.lajolla_r')
    text = replace_once(text, "muted='#4B5563'", "muted='#5E6875'")
    text = replace_once(text, "'#F7F8FA'", "'#F6F8FA'")
    text = replace_once(text, "'#161D25'", "'#000000'")
    text = replace_once(text, 'P2_Fig2_clinic_stratified_heatmap.', 'P2_Fig2_clinic_stratified_heatmap_optionE.')
    return text
