# 🖼️ Assets — Plot Gallery

This folder contains **12 reference images** covering every major Seaborn plot category.  
They are used in the main `README.md` and serve as a visual index you can browse before opening any notebook.

> To regenerate all images (e.g. after a style change), run:
> ```bash
> python assets/_gen_assets.py
> ```

---

## Image Catalogue

| File | Covers | Datasets Used |
|---|---|---|
| `distribution_overview.png` | histplot, kdeplot (uni + bi), ecdfplot, rugplot, stacked hist | tips, penguins, iris |
| `categorical_overview.png` | stripplot, swarmplot, boxplot, violinplot, boxenplot, barplot, pointplot, countplot | tips, titanic |
| `relational_overview.png` | scatterplot (hue+style+size), lineplot (CI bands), flights heatmap | penguins, fmri, flights |
| `regression_overview.png` | regplot (linear, poly, lowess), residplot, logistic regression | tips, anscombe, titanic |
| `matrix_overview.png` | annotated heatmap, masked correlation heatmap, feature heatmap | flights, penguins, iris |
| `pairplot_penguins.png` | pairplot with KDE diagonal, hue by species | penguins |
| `themes_comparison.png` | All 5 Seaborn styles side-by-side | tips |
| `color_palettes.png` | 10 palettes: qualitative, sequential, diverging | — (swatches) |
| `grids_overview.png` | Axes-level plots placed inside a plt.subplots grid | penguins |
| `jointplot_tips.png` | jointplot with regression + marginal KDE | tips |
| `facetgrid_tips.png` | FacetGrid with col=time, row=sex + regression overlay | tips |
| `real_world_titanic.png` | End-to-end EDA: age hist, survival by class, violin, correlation | titanic |

---

## Thumbnails

### Distribution Plots
![distribution](distribution_overview.png)

### Categorical Plots
![categorical](categorical_overview.png)

### Relational Plots
![relational](relational_overview.png)

### Regression Plots
![regression](regression_overview.png)

### Matrix Plots
![matrix](matrix_overview.png)

### Pairplot — Penguins
![pairplot](pairplot_penguins.png)

### Themes Comparison
![themes](themes_comparison.png)

### Color Palettes
![palettes](color_palettes.png)

### Multi-Plot Grids
![grids](grids_overview.png)

### JointPlot — Tips
![jointplot](jointplot_tips.png)

### FacetGrid — Tips
![facetgrid](facetgrid_tips.png)

### Real-World EDA — Titanic
![titanic](real_world_titanic.png)
