# 🌊 Seaborn — Complete Visual Learning Guide

*A structured, hands-on journey through statistical data visualization with Python and Seaborn — from first plot to production-ready dashboards.*

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/Seaborn-0.13-teal?style=for-the-badge&logo=python&logoColor=white" alt="Seaborn 0.13"/>
  <img src="https://img.shields.io/badge/Jupyter-Notebook-orange?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter Notebook"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License MIT"/>
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge" alt="Status: Active"/>
</p>

---

## 📋 Table of Contents

1. [About This Repository](#1-about-this-repository)
2. [🗺️ Repository Architecture](#2-️-repository-architecture)
3. [📚 Module Overview](#3--module-overview)
4. [🧭 Seaborn API Map](#4--seaborn-api-map)
5. [📂 Datasets](#5--datasets)
6. [🚀 Quick Start](#6--quick-start)
7. [📊 Plot Type Decision Guide](#7--plot-type-decision-guide)
8. [🎨 Themes & Palettes Quick Reference](#8--themes--palettes-quick-reference)
9. [📈 Learning Path](#9--learning-path)
10. [🔧 Tips & Best Practices](#10--tips--best-practices)
11. [📦 Dependencies](#11--dependencies)
12. [📄 License](#12--license)
13. [🙏 Acknowledgements](#13--acknowledgements)

---

## 1. About This Repository

This repository is a complete, self-contained learning guide for **Seaborn**, Python's premier statistical visualization library. It is designed for data analysts, scientists, and engineers who want to move beyond basic charts and develop a deep, practical understanding of how to communicate data visually. Each module follows a deliberate progression — introducing theory, demonstrating API usage with real datasets, and building toward the kind of polished, publication-quality figures used in real-world projects. What sets this guide apart is its structured curriculum: rather than a loose collection of examples, every notebook connects to the ones before and after it, reinforcing concepts and gradually expanding your toolkit from first principles to advanced customization.

---

## 2. 🗺️ Repository Architecture

```
Seaborn/
├── 00_Cheatsheet_and_Quick_Reference/
│   └── 00_Seaborn_Cheatsheet.ipynb        ← full API cheatsheet
├── 01_Introduction/
│   └── 01_Introduction_to_Seaborn.ipynb
├── 02_Data_Structures_and_Setup/
│   └── 02_Data_Structures_and_Setup.ipynb
├── 03_Distribution_Plots/
│   └── 03_Distribution_Plots.ipynb
├── 04_Categorical_Plots/
│   └── 04_Categorical_Plots.ipynb
├── 05_Relational_Plots/
│   └── 05_Relational_Plots.ipynb
├── 06_Regression_Plots/
│   └── 06_Regression_Plots.ipynb
├── 07_Matrix_Plots/
│   └── 07_Matrix_Plots.ipynb
├── 08_Multi_Plot_Grids/
│   └── 08_Multi_Plot_Grids.ipynb
├── 09_Themes_and_Aesthetics/
│   └── 09_Themes_and_Aesthetics.ipynb
├── 10_Color_Palettes/
│   └── 10_Color_Palettes.ipynb
├── 11_Advanced_Customization/
│   └── 11_Advanced_Customization.ipynb
├── 12_Real_World_Projects/
│   └── 12_Real_World_Projects.ipynb
├── datasets/                               ← all 22 built-in datasets as CSV
│   ├── anagrams.csv
│   ├── anscombe.csv
│   ├── attention.csv
│   ├── brain_networks.csv
│   ├── car_crashes.csv
│   ├── diamonds.csv
│   ├── dots.csv
│   ├── dowjones.csv
│   ├── exercise.csv
│   ├── flights.csv
│   ├── fmri.csv
│   ├── geyser.csv
│   ├── glue.csv
│   ├── healthexp.csv
│   ├── iris.csv
│   ├── mpg.csv
│   ├── penguins.csv
│   ├── planets.csv
│   ├── seaice.csv
│   ├── taxis.csv
│   ├── tips.csv
│   ├── titanic.csv
│   ├── DATASETS_REFERENCE.ipynb           ← interactive dataset explorer
│   └── README.md                          ← dataset catalogue & docs
├── assets/                                ← saved figures go here
├── .gitignore
├── environment.yml                        ← conda environment
├── requirements.txt                       ← pip dependencies
└── README.md
```

### Module Directory

| #   | Folder                              | Notebook                        | Topics Covered                                                              |
|-----|-------------------------------------|---------------------------------|-----------------------------------------------------------------------------|
| 00  | `00_Cheatsheet_and_Quick_Reference` | `00_Seaborn_Cheatsheet`         | Full API quick-reference, every plot type, all params, palette switcher     |
| 01  | `01_Introduction`                   | `01_Introduction_to_Seaborn`    | Library overview, Seaborn vs Matplotlib, first plot, datasets               |
| 02  | `02_Data_Structures_and_Setup`      | `02_Data_Structures_and_Setup`  | Tidy data, wide vs long format, `load_dataset`, environment setup           |
| 03  | `03_Distribution_Plots`             | `03_Distribution_Plots`         | Histograms, KDE, ECDF, rug plots, univariate & bivariate distributions      |
| 04  | `04_Categorical_Plots`              | `04_Categorical_Plots`          | Box, violin, strip, swarm, bar, count, point plots                          |
| 05  | `05_Relational_Plots`               | `05_Relational_Plots`           | Scatter plots, line plots, `relplot`, hue/size/style encoding               |
| 06  | `06_Regression_Plots`               | `06_Regression_Plots`           | `regplot`, `lmplot`, residuals, polynomial & robust regression              |
| 07  | `07_Matrix_Plots`                   | `07_Matrix_Plots`               | Heatmaps, cluster maps, correlation matrices, annotation                    |
| 08  | `08_Multi_Plot_Grids`               | `08_Multi_Plot_Grids`           | FacetGrid, PairGrid, pairplot, map functions, grid customization            |
| 09  | `09_Themes_and_Aesthetics`          | `09_Themes_and_Aesthetics`      | Styles, contexts, `set_theme`, `despine`, font and axis control             |
| 10  | `10_Color_Palettes`                 | `10_Color_Palettes`             | Qualitative, sequential, diverging palettes, `color_palette`, `cubehelix`  |
| 11  | `11_Advanced_Customization`         | `11_Advanced_Customization`     | Matplotlib interop, annotations, compound figures, `fig.savefig`           |
| 12  | `12_Real_World_Projects`            | `12_Real_World_Projects`        | End-to-end EDA, storytelling with data, dashboard-style layouts             |
| —   | `datasets/`                         | `DATASETS_REFERENCE`            | All 22 built-in datasets as CSV + interactive explorer notebook             |

---

## 3. 📚 Module Overview

---

### Module 01 — Introduction to Seaborn

A high-level orientation to the library: what it is, why it exists, and how it sits on top of Matplotlib to provide a higher-level statistical graphics interface.

**Key Concepts**
- What Seaborn solves that Matplotlib doesn't out of the box
- The relationship between Seaborn, Matplotlib, and Pandas
- Figure-level vs axes-level function distinction (preview)
- Built-in datasets for practice (`tips`, `iris`, `titanic`, `penguins`)
- Creating your first plot in three lines of code
- Understanding the anatomy of a Seaborn figure

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.set_theme()` | Apply a default theme globally |
| `sns.load_dataset()` | Load a built-in practice dataset |
| `sns.scatterplot()` | Quick introductory scatter |
| `sns.get_dataset_names()` | List all available datasets |

---

### Module 02 — Data Structures & Setup

Covers the data formats Seaborn expects and how to get your data into the right shape before plotting.

**Key Concepts**
- Tidy (long) data format vs wide format and why it matters
- Melting wide DataFrames with `pd.melt()`
- Mapping DataFrame columns to visual attributes (hue, size, style)
- Working with categorical dtypes for correct ordering
- Handling missing values before plotting
- Setting up a reproducible Jupyter environment

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `pd.melt()` | Reshape wide → long format |
| `pd.Categorical()` | Encode ordered categories |
| `sns.load_dataset()` | Built-in tidy datasets |
| `sns.axes_style()` | Inspect current style context |

---

### Module 03 — Distribution Plots

Explores the full suite of tools for visualizing how a single variable (or pair of variables) is distributed across its range.

**Key Concepts**
- Histograms: bin width, normalization, cumulative
- Kernel Density Estimation (KDE): bandwidth and kernel choice
- ECDF plots for robust distribution comparison
- Rug plots as marginal distribution indicators
- Bivariate distributions with contour and fill
- Combining multiple distribution layers on one axes

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.histplot()` | Histogram with optional KDE overlay |
| `sns.kdeplot()` | Smooth density estimate |
| `sns.ecdfplot()` | Empirical cumulative distribution |
| `sns.rugplot()` | Individual observation tick marks |
| `sns.displot()` | Figure-level distribution interface |

---

### Module 04 — Categorical Plots

Covers the full range of plots for displaying distributions and summaries when one axis is categorical.

**Key Concepts**
- Strip and swarm plots for showing all data points
- Box plots and violin plots for distributional summaries
- Enhanced box plots (`boxenplot`) for large datasets
- Bar plots and point plots for aggregate statistics with error bars
- Count plots for frequency visualization
- Ordering categories and controlling orientation

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.boxplot()` | Quartile-based distribution summary |
| `sns.violinplot()` | KDE-based distribution shape |
| `sns.barplot()` | Aggregated mean with confidence interval |
| `sns.countplot()` | Observation frequency per category |
| `sns.swarmplot()` | Non-overlapping point scatter |
| `sns.catplot()` | Figure-level categorical interface |

---

### Module 05 — Relational Plots

Focuses on visualizing relationships between two or more numerical variables, with semantic encoding for additional dimensions.

**Key Concepts**
- Scatter plots for two numerical variables
- Line plots for ordered / time-series data
- Encoding a third variable via hue, size, and style
- Multiple semantic mappings simultaneously
- Using `relplot` to facet across a third variable
- Controlling legend and marker appearance

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.scatterplot()` | Numerical x–y relationship |
| `sns.lineplot()` | Trend / time-series with aggregation |
| `sns.relplot()` | Figure-level relational interface |

---

### Module 06 — Regression Plots

Introduces linear and non-linear model fitting overlaid on scatter data, useful for communicating trends and model fit.

**Key Concepts**
- Fitting and plotting a simple linear regression with confidence band
- Polynomial and lowess (non-parametric) fits
- Robust regression to reduce outlier influence
- Residual plots for model diagnostics
- Conditioning regression on categorical variables with `lmplot`
- Interpreting confidence intervals on regression lines

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.regplot()` | Axes-level scatter + regression line |
| `sns.lmplot()` | Figure-level regression with faceting |
| `sns.residplot()` | Plot regression residuals |

---

### Module 07 — Matrix Plots

Covers grid-based plots that display relationships across all pairs of variables or the structure of a matrix (e.g., a correlation matrix).

**Key Concepts**
- Heatmaps for correlation matrices and pivot tables
- Annotating cells with values
- Color normalization and diverging palettes for signed data
- Hierarchical clustering with `clustermap`
- Row and column dendrograms
- Masking the upper triangle for cleaner correlation views

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.heatmap()` | Colored matrix visualization |
| `sns.clustermap()` | Heatmap with hierarchical clustering |
| `df.corr()` | Compute pairwise correlation matrix |

---

### Module 08 — Multi-Plot Grids

Demonstrates how to build compound figures that show the same relationship across subsets of data using Seaborn's grid objects.

**Key Concepts**
- `FacetGrid` for conditioning plots on row/column variables
- Mapping any plot function onto a grid with `.map()` and `.map_dataframe()`
- `PairGrid` for a fully customizable pairwise matrix
- `pairplot` as a high-level `PairGrid` shortcut
- Adding legends, titles, and axis labels to grids
- Combining figure-level and axes-level plots in one figure

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.FacetGrid()` | Multi-panel conditional grid |
| `sns.PairGrid()` | Customizable pairwise grid |
| `sns.pairplot()` | Quick pairwise relationship overview |
| `g.map()` | Apply a plot function to each facet |

---

### Module 09 — Themes & Aesthetics

Explains how to control the overall look and feel of figures at a global and per-figure level.

**Key Concepts**
- The five built-in styles: `darkgrid`, `whitegrid`, `dark`, `white`, `ticks`
- Context scaling for different output targets (paper, notebook, talk, poster)
- Temporarily overriding style with context managers
- Removing spines with `sns.despine()`
- Controlling font family, size, and line widths
- Composing custom style dictionaries with `set_theme`

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.set_theme()` | Set global style and context |
| `sns.set_style()` | Control background and gridlines |
| `sns.set_context()` | Scale element sizes for output target |
| `sns.despine()` | Remove top and right spines |
| `sns.axes_style()` | Context manager for local style override |

---

### Module 10 — Color Palettes

A deep dive into Seaborn's color system: choosing, building, and applying palettes that communicate the nature of your data accurately.

**Key Concepts**
- Qualitative palettes for unordered categorical data
- Sequential palettes for ordered / continuous data
- Diverging palettes for data with a meaningful midpoint
- Building custom palettes with `color_palette()`
- The `cubehelix` system for perceptually uniform colors
- Accessibility considerations (colorblind-safe palettes)

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `sns.color_palette()` | Create or inspect a palette |
| `sns.set_palette()` | Apply a palette globally |
| `sns.palplot()` | Visualize a palette as swatches |
| `sns.cubehelix_palette()` | Generate a perceptually uniform ramp |
| `sns.diverging_palette()` | Create a custom diverging palette |
| `sns.light_palette()` | Sequential palette from light to color |

---

### Module 11 — Advanced Customization

Covers the bridge between Seaborn and the underlying Matplotlib layer for cases where the high-level API doesn't reach far enough.

**Key Concepts**
- Accessing the underlying `Axes` and `Figure` objects from Seaborn plots
- Adding annotations, text, and arrows with Matplotlib
- Combining Seaborn plots with custom Matplotlib subplots
- Saving figures at publication quality (`dpi`, `bbox_inches`, format)
- Styling individual plot elements post-render
- Embedding Seaborn plots in larger dashboard-style layouts

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| `plt.subplots()` | Create a custom Matplotlib axes layout |
| `ax.set()` | Batch-set axes properties |
| `ax.annotate()` | Add annotations to a plot |
| `fig.savefig()` | Export figure to file |
| `sns.move_legend()` | Reposition a figure-level legend |

---

### Module 12 — Real-World Projects

Applies everything from prior modules to complete, end-to-end exploratory data analysis and visualization projects on real datasets.

**Key Concepts**
- Structuring an EDA workflow: load → clean → explore → visualize
- Telling a coherent story with a sequence of plots
- Choosing the right plot for the analytical question at each step
- Composing multi-panel figures that read as a single narrative
- Exporting a polished figure set for a report or presentation
- Critique and iteration: improving a "first draft" visualization

**Key Functions / APIs**

| Function | Purpose |
|---|---|
| Full Seaborn API | Applied in combination |
| `pandas` aggregation | Group, pivot, resample |
| `matplotlib.gridspec` | Custom subplot layout |
| `fig.savefig()` | Export final figures |

---

## 4. 🧭 Seaborn API Map

Seaborn organizes its functions into two layers. Understanding the distinction before you start will save significant debugging time.

```
Seaborn API
│
├── Figure-Level Functions
│   (return a Grid object: FacetGrid, PairGrid, or JointGrid)
│   (manage their own Figure — do not pass ax=)
│   │
│   ├── relplot()       → kind: "scatter" | "line"
│   ├── displot()       → kind: "hist" | "kde" | "ecdf"
│   ├── catplot()       → kind: "strip" | "swarm" | "box" | "violin"
│   │                              "boxen" | "bar" | "point" | "count"
│   ├── lmplot()        → linear model with optional faceting
│   ├── pairplot()      → pairwise relationships across all columns
│   └── jointplot()     → joint distribution + marginal distributions
│
└── Axes-Level Functions
    (return a Matplotlib Axes object)
    (can be placed in any axes with ax= parameter)
    │
    ├── Relational
    │   ├── scatterplot()
    │   └── lineplot()
    │
    ├── Distribution
    │   ├── histplot()
    │   ├── kdeplot()
    │   ├── ecdfplot()
    │   └── rugplot()
    │
    ├── Categorical
    │   ├── stripplot()      boxplot()      barplot()
    │   ├── swarmplot()      violinplot()   pointplot()
    │   └── boxenplot()                     countplot()
    │
    ├── Regression
    │   ├── regplot()
    │   └── residplot()
    │
    └── Matrix
        ├── heatmap()
        └── clustermap()     ← technically returns a ClusterGrid (figure-level)
```

> **Rule of thumb:** Use figure-level functions when you want faceting or a self-contained figure. Use axes-level functions when you need to embed a Seaborn plot inside a larger Matplotlib figure.

---

## 5. 📂 Datasets

All **22 Seaborn built-in datasets** are saved locally as CSV files in the `datasets/` folder so every notebook runs fully **offline** — no internet dependency after the first setup.

### Complete Dataset Catalogue

| Dataset | Rows | Cols | Domain | Key Use |
|---|---|---|---|---|
| `anagrams` | 20 | 5 | Psychology | Recall experiment — `barplot`, `lineplot` |
| `anscombe` | 44 | 3 | Statistics | Quartet demonstration — `regplot`, `scatterplot` |
| `attention` | 60 | 5 | Cognitive science | Performance scores — `lineplot`, `boxplot` |
| `brain_networks` | 923 | 63 | Neuroscience | fMRI connectivity — `heatmap`, `clustermap` |
| `car_crashes` | 50 | 8 | Road safety | US crash stats by state — `barplot`, `heatmap` |
| `diamonds` | 500 | 10 | Retail / gemology | Price & quality — `scatterplot`, `boxplot` |
| `dots` | 848 | 5 | Neuroscience | Neural firing rates — `lineplot`, `relplot` |
| `dowjones` | 1304 | 2 | Finance | Monthly DJIA index — `lineplot`, `displot` |
| `exercise` | 90 | 6 | Health | Pulse under conditions — `lineplot`, `barplot` |
| `flights` | 144 | 3 | Aviation | Passengers 1949–1960 — `heatmap` (pivoted) |
| `fmri` | 1064 | 5 | Neuroscience | BOLD signal over time — `lineplot`, `relplot` |
| `geyser` | 272 | 2 | Geology | Old Faithful bimodal — `kdeplot`, `jointplot` |
| `glue` | 64 | 5 | NLP / ML | Benchmark scores — `barplot`, `heatmap` |
| `healthexp` | 274 | 4 | Economics | Health spend vs life expectancy — `regplot` |
| `iris` | 150 | 5 | Biology | Classic classification — `pairplot`, `violinplot` |
| `mpg` | 398 | 9 | Automotive | Fuel efficiency — `scatterplot`, `regplot` |
| `penguins` | 344 | 7 | Biology | Species classification — `pairplot`, `scatterplot` |
| `planets` | 1035 | 6 | Astronomy | Exoplanet discoveries — `histplot`, `scatterplot` |
| `seaice` | 13175 | 2 | Climate | Arctic ice extent 1979–2020 — `lineplot` |
| `taxis` | 6433 | 14 | Transport | NYC taxi rides — `boxplot`, `heatmap` |
| `tips` | 244 | 7 | Restaurant | Tipping behaviour — `scatterplot`, `regplot` |
| `titanic` | 891 | 15 | History | Survival analysis — `barplot`, `violinplot` |

### Loading a Dataset

```python
# Option 1 — from Seaborn (requires internet on first call, then cached)
import seaborn as sns
df = sns.load_dataset('tips')

# Option 2 — from local CSV (always works offline)
import pandas as pd
df = pd.read_csv('datasets/tips.csv')
```

> See [`datasets/README.md`](datasets/README.md) for the full column-level reference and [`datasets/DATASETS_REFERENCE.ipynb`](datasets/DATASETS_REFERENCE.ipynb) for an interactive explorer of all 22 datasets.

---

## 6. 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- `pip` or `conda` package manager
- A Jupyter-compatible environment (JupyterLab, Jupyter Notebook, or VS Code with the Jupyter extension)
- Basic familiarity with Python and Pandas DataFrames

### Installation

**Using pip:**

```bash
pip install seaborn matplotlib pandas numpy jupyter
```

**Using conda (recommended for Anaconda/Miniconda users):**

```bash
conda install seaborn matplotlib pandas numpy jupyter -c conda-forge
```

**Verify the installation:**

```python
import seaborn as sns
print(sns.__version__)  # Should print 0.13.x
```

### Running the Notebooks

**Step 1 — Clone or download the repository:**

```bash
git clone https://github.com/your-username/seaborn-learning-guide.git
cd seaborn-learning-guide
```

**Step 2 — Install dependencies (choose one):**

```bash
# pip
pip install -r requirements.txt

# conda (creates a dedicated environment)
conda env create -f environment.yml
conda activate seaborn-learning
```

**Step 3 — Launch Jupyter:**

```bash
jupyter lab
# or
jupyter notebook
```

**Step 3 — Open notebooks in order.**

Navigate to any module folder and open the `.ipynb` file. Run cells top to bottom with `Shift + Enter`.

> **Recommended order:** Work through modules 01 → 12 sequentially on your first pass. Modules 01–02 establish vocabulary and data conventions that every later module relies on. After completing the full sequence, any module works as a standalone reference.

---

## 7. 📊 Plot Type Decision Guide

Use this table to find the right chart for your analytical question quickly.

| Goal | Data Type | Recommended Plot | Function |
|---|---|---|---|
| Show distribution of one variable | Continuous | Histogram + KDE | `sns.histplot(kde=True)` |
| Compare distributions across groups | Continuous + Categorical | Violin plot | `sns.violinplot()` |
| Show distribution shape precisely | Continuous | KDE plot | `sns.kdeplot()` |
| Compare cumulative distributions | Continuous | ECDF plot | `sns.ecdfplot()` |
| Show all data points per category | Continuous + Categorical | Swarm plot | `sns.swarmplot()` |
| Summarize group statistics | Continuous + Categorical | Box plot | `sns.boxplot()` |
| Show group means with error bars | Continuous + Categorical | Bar plot | `sns.barplot()` |
| Count observations per category | Categorical | Count plot | `sns.countplot()` |
| Find relationship between two variables | Continuous × Continuous | Scatter plot | `sns.scatterplot()` |
| Show trend over time | Continuous (ordered) | Line plot | `sns.lineplot()` |
| Fit and show a linear trend | Continuous × Continuous | Regression plot | `sns.regplot()` |
| Check regression assumptions | Continuous × Continuous | Residual plot | `sns.residplot()` |
| Show correlations across all variables | Multiple Continuous | Heatmap | `sns.heatmap(df.corr())` |
| Explore all pairwise relationships | Multiple Continuous | Pair plot | `sns.pairplot()` |
| Show joint + marginal distributions | Continuous × Continuous | Joint plot | `sns.jointplot()` |
| Compare groups across multiple panels | Any + Categorical facet | Facet grid | `sns.FacetGrid()` |
| Show proportions within groups | Stacked Categorical | Stacked bar / `catplot` | `sns.catplot(kind="bar")` |
| Visualize a clustered matrix | Matrix | Cluster map | `sns.clustermap()` |

---

## 8. 🎨 Themes & Palettes Quick Reference

### Built-in Styles

| Style Name | Background | Grid | Best Use Case |
|---|---|---|---|
| `darkgrid` | Dark grey | White grid lines | General exploratory analysis, default |
| `whitegrid` | White | Grey grid lines | Presentations, reports with heavy annotation |
| `dark` | Dark grey | No grid | Highlighting colored marks on a dark canvas |
| `white` | White | No grid | Minimal, clean figures for publication |
| `ticks` | White | No grid (tick marks only) | Academic / journal-style figures |

**Apply a style:**

```python
sns.set_style("whitegrid")
# or scoped:
with sns.axes_style("ticks"):
    sns.histplot(data=df, x="value")
```

### Context Scales

| Context | Scale | Best For |
|---|---|---|
| `paper` | 0.8× | Multi-panel figures in documents |
| `notebook` | 1.0× | Default Jupyter notebook output |
| `talk` | 1.3× | Slide presentations |
| `poster` | 1.6× | Conference posters, large prints |

### Built-in Palettes

| Palette Name | Type | Best For | Example |
|---|---|---|---|
| `deep` | Qualitative | Default categorical, general use | Unordered groups |
| `muted` | Qualitative | Softer visuals, less contrast | Background categories |
| `pastel` | Qualitative | Light overlapping fills | Filled violin / box plots |
| `bright` | Qualitative | High contrast, presentations | Slide figures |
| `dark` | Qualitative | Lines and dots on white | Line charts |
| `colorblind` | Qualitative | Accessible, colorblind-safe | Any publication figure |
| `Blues` | Sequential | Ordered / magnitude data | Heatmaps, choropleth |
| `YlOrRd` | Sequential | High-intensity data gradient | Heatmaps, density |
| `viridis` | Sequential | Perceptually uniform, print-safe | Scientific figures |
| `magma` | Sequential | Dark background figures | Dark-theme outputs |
| `RdBu` | Diverging | Signed data with a neutral midpoint | Correlation matrices |
| `coolwarm` | Diverging | Positive / negative split | Residuals, deltas |
| `vlag` | Diverging | Subtle signed heatmaps | Soft correlation display |
| `cubehelix` | Sequential | Grayscale-safe prints | Publications |

**Apply a palette:**

```python
sns.set_palette("colorblind")
# or inline:
sns.barplot(data=df, x="cat", y="val", palette="Blues_d")
```

---

## 9. 📈 Learning Path

Work through the modules in three stages. Each stage builds directly on the last.

```
╔══════════════════════════════════════════════════════════════════╗
║  BEGINNER  (Modules 01–04)                                       ║
║                                                                  ║
║  01 ──► 02 ──► 03 ──► 04                                        ║
║  Intro    Data    Dist    Cat                                     ║
║           Setup   Plots   Plots                                  ║
║                                                                  ║
║  Goals: Understand the API, tidy data, and the core plot types   ║
╚══════════════════════════╦═══════════════════════════════════════╝
                           ▼
╔══════════════════════════════════════════════════════════════════╗
║  INTERMEDIATE  (Modules 05–08)                                   ║
║                                                                  ║
║  05 ──► 06 ──► 07 ──► 08                                        ║
║  Rel     Reg    Matrix  Grids                                     ║
║  Plots   Plots  Plots                                            ║
║                                                                  ║
║  Goals: Handle multi-variable data, regression, compound figures ║
╚══════════════════════════╦═══════════════════════════════════════╝
                           ▼
╔══════════════════════════════════════════════════════════════════╗
║  ADVANCED  (Modules 09–12)                                       ║
║                                                                  ║
║  09 ──► 10 ──► 11 ──► 12                                        ║
║  Theme   Color  Adv     Real                                     ║
║  Aesth   Pal    Custom  World                                    ║
║                                                                  ║
║  Goals: Produce polished, publication-ready, end-to-end figures  ║
╚══════════════════════════════════════════════════════════════════╝
```

| Level | Modules | Skills Unlocked |
|---|---|---|
| Beginner | 01 – 04 | Core API, tidy data, distribution & categorical plots |
| Intermediate | 05 – 08 | Relational plots, regression, matrix plots, facet grids |
| Advanced | 09 – 12 | Themes, color theory, Matplotlib interop, real EDA projects |

---

## 🖼️ Plot Gallery

A preview of every chart category covered in the notebooks. Full-resolution versions are in [`assets/`](assets/).

**Distribution Plots**
![distribution overview](assets/distribution_overview.png)

**Categorical Plots**
![categorical overview](assets/categorical_overview.png)

**Relational Plots**
![relational overview](assets/relational_overview.png)

**Regression Plots**
![regression overview](assets/regression_overview.png)

**Matrix Plots**
![matrix overview](assets/matrix_overview.png)

**Pairplot — Palmer Penguins**
![pairplot penguins](assets/pairplot_penguins.png)

**Themes Comparison**
![themes comparison](assets/themes_comparison.png)

**Color Palettes**
![color palettes](assets/color_palettes.png)

**FacetGrid — Tips**
![facetgrid tips](assets/facetgrid_tips.png)

**Real-World EDA — Titanic**
![real world titanic](assets/real_world_titanic.png)

---

## 10. 🔧 Tips & Best Practices

1. **Always use tidy (long) data.** Seaborn's `hue`, `size`, and `style` parameters all expect a column name in a long-format DataFrame. If your data is wide, reshape it with `pd.melt()` before plotting — most confusion with Seaborn traces back to data shape.

2. **Know which layer you're in.** Figure-level functions (`relplot`, `displot`, `catplot`, etc.) own their own `Figure` and don't accept an `ax=` argument. If you're placing a Seaborn plot inside a `plt.subplots()` layout, use the corresponding axes-level function instead.

3. **Set your theme once at the top.** Call `sns.set_theme(style="whitegrid", context="notebook", palette="colorblind")` at the top of your notebook. It applies globally for the session and keeps all figures consistent without repeating style arguments on every call.

4. **Choose your palette to match data semantics.** Use qualitative palettes for unordered categories, sequential palettes for magnitude-ordered data, and diverging palettes for data with a meaningful zero or midpoint. The default `deep` palette is qualitative — don't use it for a continuous color scale.

5. **Use `colorblind` or `viridis` for any shared work.** Roughly 8% of people have some form of color vision deficiency. The `colorblind` palette and `viridis`/`magma` sequential palettes remain distinguishable in both color and grayscale print.

6. **Control figure size before you plot.** Set `plt.figure(figsize=(10, 5))` or pass `height=` and `aspect=` to figure-level functions. Trying to resize after the fact is awkward and sometimes breaks tight layouts.

7. **Save figures at high resolution.** Use `fig.savefig("output.png", dpi=300, bbox_inches="tight")`. The `bbox_inches="tight"` argument prevents labels and titles from being clipped at the edge.

8. **Don't annotate inside the plot function.** Add text, arrows, and reference lines after the Seaborn call using the returned `ax` object: `ax.axhline()`, `ax.text()`, `ax.annotate()`. This keeps your visualization code and annotation logic cleanly separated.

9. **Sort categories explicitly.** Seaborn respects Pandas `Categorical` dtype order. Convert a column with `pd.Categorical(df["col"], categories=[...], ordered=True)` before plotting to control bar/box order rather than relying on insertion order.

10. **Profile before you facet.** `FacetGrid` with many levels creates many subplots and can become unreadable. If you have more than six or seven facet levels, consider using `hue` encoding on a single plot, or filtering to the most relevant subset before faceting.

---

## 11. 📦 Dependencies

| Package | Minimum Version | Purpose |
|---|---|---|
| `seaborn` | 0.13.0 | Statistical visualization library |
| `matplotlib` | 3.6.0 | Underlying rendering and figure management |
| `pandas` | 1.5.0 | DataFrame manipulation and tidy data handling |
| `numpy` | 1.23.0 | Numerical arrays, random data generation |
| `scipy` | 1.9.0 | Statistical functions used by Seaborn internally |
| `jupyter` | 1.0.0 | Interactive notebook environment |
| `jupyterlab` | 3.0.0 | Modern notebook interface (optional, recommended) |

Install all at once:

```bash
pip install seaborn>=0.13 matplotlib>=3.6 pandas>=1.5 numpy>=1.23 scipy>=1.9 jupyterlab
```

---

## 12. 📄 License

This repository is licensed under the **MIT License**.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files, to deal in the Software
without restriction, including without limitation the rights to use, copy,
modify, merge, publish, distribute, sublicense, and/or sell copies of the
Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 13. 🙏 Acknowledgements

- **[Michael Waskom](https://github.com/mwaskom)** — creator and primary author of Seaborn. His thoughtful API design and the accompanying documentation set the standard for how a visualization library should work and be explained.
- **[Seaborn Official Documentation](https://seaborn.pydata.org/)** — the authoritative reference for all API details, gallery examples, and design rationale. Many examples in this repository draw directly from the patterns demonstrated there.
- **[Matplotlib](https://matplotlib.org/)** — the foundation on which Seaborn is built. Understanding Matplotlib's figure/axes model is essential for going beyond Seaborn's defaults.
- **[The Pandas Project](https://pandas.pydata.org/)** — Seaborn's native data format is the Pandas DataFrame, and familiarity with Pandas is a prerequisite for getting the most out of this library.
- The broader open-source scientific Python community (`NumPy`, `SciPy`, `statsmodels`) whose libraries Seaborn integrates for statistical computation.

---

<p align="center">
  <i>Built with 🌊 Seaborn · 🐍 Python · 📓 Jupyter</i><br/>
  <i>Happy plotting.</i>
</p>
