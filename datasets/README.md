# 📊 Datasets — Reference Guide

## Overview

This folder contains all 22 Seaborn built-in datasets saved as local CSV files. Notebooks load data directly from here, so everything runs offline without any internet dependency — no calls to the Seaborn GitHub CDN required.

---

## How to Load

```python
# Method 1: Load via Seaborn (requires internet first time)
import seaborn as sns
df = sns.load_dataset('tips')

# Method 2: Load local CSV (always works offline)
import pandas as pd
df = pd.read_csv('../datasets/tips.csv')
```

---

## Complete Dataset Catalogue

| File | Domain | Rows | Columns | Column Names | Description | Recommended Plots |
|------|--------|------|---------|--------------|-------------|-------------------|
| `anagrams.csv` | Psychology | 20 | 5 | subidr, attnr, num1, num2, num3 | Memory experiment measuring recall under different conditions | barplot, lineplot |
| `anscombe.csv` | Statistics | 44 | 3 | dataset, x, y | Anscombe's Quartet — 4 datasets with identical summary stats but very different shapes | scatterplot, regplot |
| `attention.csv` | Psychology | 60 | 5 | Unnamed:0, subject, attention, solutions, score | Attention task performance across subjects and conditions | barplot, boxplot, lineplot |
| `brain_networks.csv` | Neuroscience | 923 | 63 | network, 1..62 | Resting-state fMRI brain network connectivity matrix | heatmap, clustermap |
| `car_crashes.csv` | Safety | 50 | 8 | total, speeding, alcohol, not_distracted, no_previous, ins_premium, ins_losses, abbrev | US road crash statistics aggregated by state | regplot, barplot, heatmap |
| `diamonds.csv` | Retail | 500 | 10 | carat, cut, color, clarity, depth, table, price, x, y, z | Diamond pricing and quality attributes (sample of the full ggplot2 dataset) | scatterplot, boxplot, heatmap |
| `dots.csv` | Neuroscience | 848 | 5 | align, choice, time, coherence, firing_rate | Neural firing rates recorded during a motion discrimination task | lineplot, relplot |
| `dowjones.csv` | Finance | 1304 | 2 | Date, Price | Monthly Dow Jones Industrial Average closing prices | lineplot, displot |
| `exercise.csv` | Health | 90 | 6 | Unnamed:0, id, diet, pulse, time, kind | Exercise trial measuring pulse rate under different diet and activity conditions | lineplot, boxplot, barplot |
| `flights.csv` | Aviation | 144 | 3 | year, month, passengers | Monthly airline passenger counts from 1949 to 1960 | heatmap (pivoted), lineplot |
| `fmri.csv` | Neuroscience | 1064 | 5 | subject, timepoint, event, region, signal | fMRI BOLD signal measured over time across brain regions | lineplot, relplot |
| `geyser.csv` | Geology | 272 | 2 | duration, waiting | Old Faithful geyser eruption duration and inter-eruption wait times | kdeplot, scatterplot, histplot |
| `glue.csv` | NLP / ML | 64 | 5 | Model, Task, Score, Type, Year | NLP model scores on GLUE benchmark tasks | barplot, heatmap |
| `healthexp.csv` | Economics | 274 | 4 | Year, Country, Spending_USD, Life_Expectancy | Health spending vs. life expectancy by country and year | scatterplot, lineplot, regplot |
| `iris.csv` | Biology | 150 | 5 | sepal_length, sepal_width, petal_length, petal_width, species | Classic Fisher iris flower measurements across three species | pairplot, boxplot, violinplot |
| `mpg.csv` | Automotive | 398 | 9 | mpg, cylinders, displacement, horsepower, weight, acceleration, model_year, origin, name | Car fuel efficiency and engine attributes | scatterplot, regplot, boxplot |
| `penguins.csv` | Biology | 344 | 7 | species, island, bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, sex | Palmer Archipelago penguin morphological measurements | pairplot, violinplot, scatterplot |
| `planets.csv` | Astronomy | 1035 | 6 | method, number, orbital_period, mass, distance, year | Exoplanet discoveries catalogued by detection method and year | scatterplot, histplot, barplot |
| `seaice.csv` | Climate | 13175 | 2 | Date, Extent | Arctic sea ice extent measurements from 1979 to 2020 | lineplot, displot |
| `taxis.csv` | Transport | 6433 | 14 | pickup, dropoff, passengers, distance, fare, tip, tolls, total, color, payment, pickup_zone, dropoff_zone, pickup_borough, dropoff_borough | NYC taxi ride records with fare breakdown and zone information | scatterplot, boxplot, heatmap, regplot |
| `tips.csv` | Restaurant | 244 | 7 | total_bill, tip, sex, smoker, day, time, size | Restaurant tipping behaviour across meals, days, and party sizes | scatterplot, regplot, barplot, violinplot |
| `titanic.csv` | History | 891 | 15 | survived, pclass, sex, age, sibsp, parch, fare, embarked, class, who, adult_male, deck, embark_town, alive, alone | Titanic passenger survival data with demographic and ticket attributes | barplot, violinplot, heatmap, countplot |

---

## Dataset Size Summary

| File | Size | Rows | Good for |
|------|------|------|----------|
| `anagrams.csv` | Small | 20 | Quick demos, teaching examples |
| `anscombe.csv` | Small | 44 | Demos, illustrating regression concepts |
| `attention.csv` | Small | 60 | Teaching, grouped comparisons |
| `geyser.csv` | Small | 272 | Distribution and density plots |
| `iris.csv` | Small | 150 | Classification demos, pairplots |
| `tips.csv` | Small | 244 | Beginner analysis, most plot types |
| `exercise.csv` | Small | 90 | Longitudinal demos |
| `car_crashes.csv` | Small | 50 | State-level comparisons |
| `glue.csv` | Small | 64 | Model benchmarking, heatmaps |
| `flights.csv` | Medium | 144 | Time series, pivot heatmaps |
| `healthexp.csv` | Medium | 274 | Multi-country trend analysis |
| `penguins.csv` | Medium | 344 | Multivariate biology analysis |
| `mpg.csv` | Medium | 398 | Regression, automotive trends |
| `diamonds.csv` | Medium | 500 | Price modelling, distribution |
| `fmri.csv` | Medium | 1064 | Time series, signal analysis |
| `dots.csv` | Medium | 848 | Neural data, line plots |
| `planets.csv` | Medium | 1035 | Astronomical distributions |
| `brain_networks.csv` | Medium | 923 | Network/connectivity heatmaps |
| `dowjones.csv` | Large | 1304 | Financial time series |
| `taxis.csv` | Large | 6433 | Real-world EDA, fare analysis |
| `titanic.csv` | Large | 891 | Survival analysis, missing data |
| `seaice.csv` | Large | 13175 | Climate trends, long time series |

> **Size categories:** Small = fewer than 100 rows (ideal for demos), Medium = 100–1000 rows (standard analysis), Large = 1000+ rows (real-world scenarios).

---

## Notes

- **`brain_networks.csv`** and **`seaice.csv`** are the largest files. Use `.sample(n=200)` when prototyping plots to keep render times short.
- **`taxis.csv`** has datetime columns. Parse them on load:
  ```python
  df = pd.read_csv('../datasets/taxis.csv', parse_dates=['pickup', 'dropoff'])
  ```
- **`titanic.csv`** contains many `NaN` values (notably `age` and `deck`). Either drop them or fill as appropriate before plotting:
  ```python
  df = df.dropna(subset=['age'])          # drop rows missing age
  df['deck'] = df['deck'].fillna('Unknown')  # fill deck NaNs
  ```
- **`anscombe.csv`** contains four sub-datasets labelled `I`–`IV` in the `dataset` column. Filter before plotting:
  ```python
  df_I = df[df['dataset'] == 'I']
  ```
