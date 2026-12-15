"""
Generate all asset images for the Seaborn learning repository.
Run: python assets/_gen_assets.py
"""
import seaborn as sns
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np
import os

OUT = os.path.dirname(os.path.abspath(__file__))

# ── Load datasets ────────────────────────────────────────────────────────────
tips     = sns.load_dataset('tips')
penguins = sns.load_dataset('penguins').dropna()
iris     = sns.load_dataset('iris')
titanic  = sns.load_dataset('titanic')
flights  = sns.load_dataset('flights')
fmri     = sns.load_dataset('fmri')
mpg      = sns.load_dataset('mpg').dropna()
anscombe = sns.load_dataset('anscombe')

fp = flights.pivot(index='year', columns='month', values='passengers')

# ── 7. themes_comparison.png ─────────────────────────────────────────────────
styles = ['darkgrid', 'whitegrid', 'dark', 'white', 'ticks']
sns.set_theme(palette='deep')
fig, axes = plt.subplots(1, 5, figsize=(20, 4))
fig.suptitle('Seaborn Styles Comparison', fontsize=15, fontweight='bold', y=1.03)
for ax, style in zip(axes, styles):
    with sns.axes_style(style):
        sns.barplot(data=tips, x='day', y='total_bill', hue='sex', ax=ax)
        ax.set_title("style='" + style + "'", fontsize=11, fontweight='bold')
        ax.set_xlabel('Day')
        ax.set_ylabel('Total Bill')
        if style != 'ticks' and ax.get_legend():
            ax.get_legend().remove()
plt.tight_layout()
plt.savefig(os.path.join(OUT, 'themes_comparison.png'), dpi=150, bbox_inches='tight')
plt.close()
print('7/12 themes_comparison.png')

# ── 8. color_palettes.png ─────────────────────────────────────────────────────
palettes = [
    ('deep',        'Qualitative'),
    ('muted',       'Qualitative'),
    ('pastel',      'Qualitative'),
    ('bright',      'Qualitative'),
    ('colorblind',  'Qualitative — Accessible'),
    ('Blues',       'Sequential'),
    ('YlOrRd',      'Sequential'),
    ('viridis',     'Sequential (perceptual)'),
    ('RdBu',        'Diverging'),
    ('coolwarm',    'Diverging'),
]
fig, axes = plt.subplots(len(palettes), 1, figsize=(12, len(palettes) * 0.85 + 1))
fig.suptitle('Seaborn Color Palettes', fontsize=14, fontweight='bold')
for ax, (name, kind) in zip(axes, palettes):
    colors = sns.color_palette(name, 8)
    for i, c in enumerate(colors):
        ax.add_patch(plt.Rectangle((i, 0), 1, 1, color=c))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_ylabel(name, rotation=0, labelpad=80, va='center', fontsize=10)
    ax.text(8.2, 0.5, kind, va='center', fontsize=9, color='grey')
plt.tight_layout()
plt.savefig(os.path.join(OUT, 'color_palettes.png'), dpi=150, bbox_inches='tight')
plt.close()
print('8/12 color_palettes.png')

# ── 9. grids_overview.png ─────────────────────────────────────────────────────
sns.set_theme(style='whitegrid', palette='muted')
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Multi-Plot Grids Overview', fontsize=15, fontweight='bold')
sns.scatterplot(data=penguins, x='bill_length_mm', y='bill_depth_mm',
                hue='species', ax=axes[0])
axes[0].set_title('Axes-level: scatterplot\n(placed in subplot)')
axes[0].set_xlabel('Bill Length (mm)')
axes[0].set_ylabel('Bill Depth (mm)')
corr = penguins[['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g']].corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdBu_r',
            vmin=-1, vmax=1, square=True, linewidths=0.5, ax=axes[1])
axes[1].set_title('Axes-level: heatmap\n(correlation matrix)')
plt.tight_layout()
plt.savefig(os.path.join(OUT, 'grids_overview.png'), dpi=150, bbox_inches='tight')
plt.close()
print('9/12 grids_overview.png')

# ── 10. jointplot_tips.png ───────────────────────────────────────────────────
sns.set_theme(style='ticks', palette='deep')
g = sns.jointplot(data=tips, x='total_bill', y='tip',
                  kind='reg', height=6,
                  joint_kws={'scatter_kws': {'alpha': 0.5}})
g.fig.suptitle('jointplot — Tips Dataset\n(scatter + regression + marginal KDE)',
               y=1.01, fontsize=13, fontweight='bold')
plt.savefig(os.path.join(OUT, 'jointplot_tips.png'), dpi=150, bbox_inches='tight')
plt.close()
print('10/12 jointplot_tips.png')

# ── 11. facetgrid_tips.png ───────────────────────────────────────────────────
sns.set_theme(style='whitegrid', palette='pastel')
g = sns.FacetGrid(tips, col='time', row='sex', height=3, aspect=1.2,
                  margin_titles=True)
g.map_dataframe(sns.scatterplot, x='total_bill', y='tip', alpha=0.7)
g.map_dataframe(sns.regplot, x='total_bill', y='tip',
                scatter=False, line_kws={'color': 'crimson'})
g.set_axis_labels('Total Bill ($)', 'Tip ($)')
g.set_titles(col_template='{col_name}', row_template='{row_name}')
g.fig.suptitle('FacetGrid — Tips Dataset\n(col=time, row=sex)',
               y=1.03, fontsize=13, fontweight='bold')
plt.savefig(os.path.join(OUT, 'facetgrid_tips.png'), dpi=150, bbox_inches='tight')
plt.close()
print('11/12 facetgrid_tips.png')

# ── 12. real_world_titanic.png ───────────────────────────────────────────────
sns.set_theme(style='whitegrid', palette='deep')
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Real-World EDA — Titanic Dataset', fontsize=15, fontweight='bold')

tc = titanic.dropna(subset=['age'])
sns.histplot(data=tc, x='age', hue='survived', kde=True,
             multiple='stack', palette=['#e74c3c','#2ecc71'], ax=axes[0,0])
axes[0,0].set_title('Age Distribution by Survival')

sns.barplot(data=titanic, x='class', y='survived',
            hue='sex', ax=axes[0,1])
axes[0,1].set_title('Survival Rate by Class & Sex')
axes[0,1].set_ylabel('Survival Rate')

sns.violinplot(data=tc, x='class', y='age',
               hue='survived', split=True,
               palette=['#e74c3c','#2ecc71'], ax=axes[1,0])
axes[1,0].set_title('Age Distribution by Class & Survival')

num_cols = ['survived','pclass','age','fare']
tc2 = titanic[num_cols].dropna()
corr = tc2.corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdBu_r',
            vmin=-1, vmax=1, square=True, linewidths=0.5, ax=axes[1,1])
axes[1,1].set_title('Feature Correlation Matrix')

plt.tight_layout()
plt.savefig(os.path.join(OUT, 'real_world_titanic.png'), dpi=150, bbox_inches='tight')
plt.close()
print('12/12 real_world_titanic.png')

print('\nAll 12 assets generated successfully.')
