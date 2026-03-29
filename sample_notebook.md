# Data Science Analysis Report

**Author:** Jane Smith  
**Date:** 2024-11-01  
**Project:** Sales Trend Analysis

---

## Overview

This report presents an end-to-end exploratory data analysis (EDA) of quarterly sales data.
We examine trends, distributions, and correlations to uncover actionable insights.

### Objectives

1. Load and inspect the dataset
2. Clean and pre-process the data
3. Perform statistical analysis
4. Visualise key metrics
5. Summarise findings


## 1. Environment Setup

We begin by importing the required libraries.  
All computations are performed with `numpy` and `pandas`; plots are rendered with `matplotlib`.



```python
import numpy as np
import pandas as pd
import matplotlib
import sys

print("Libraries loaded successfully.")
print(f"NumPy  : {np.__version__}")
print(f"Pandas : {pd.__version__}")

```

    Libraries loaded successfully.
    NumPy  : 1.26.2
    Pandas : 2.1.3
    

## 2. Data Loading

The dataset contains monthly sales figures across four product categories.
Below we construct a representative DataFrame for demonstration purposes.

> **Note:** In a real workflow this cell would load from a CSV or database connection.



```python
data = {
    'Quarter':     ['Q1', 'Q2', 'Q3', 'Q4'],
    'Electronics': [45200, 52100, 61800, 78300],
    'Clothing':    [12300, 14500, 16200, 21500],
    'Furniture':   [28400, 31200, 29800, 35600],
    'Food':        [ 9800, 10500, 11200, 13400],
}

df = pd.DataFrame(data)
df

```




<table border='1'><thead><tr><th>Quarter</th><th>Electronics</th><th>Clothing</th><th>Furniture</th><th>Food</th></tr></thead><tbody><tr><td>Q1</td><td>45200</td><td>12300</td><td>28400</td><td>9800</td></tr><tr><td>Q2</td><td>52100</td><td>14500</td><td>31200</td><td>10500</td></tr><tr><td>Q3</td><td>61800</td><td>16200</td><td>29800</td><td>11200</td></tr><tr><td>Q4</td><td>78300</td><td>21500</td><td>35600</td><td>13400</td></tr></tbody></table>



## 3. Statistical Summary

The table below shows descriptive statistics (mean, std, min/max) for each category.



```python
numeric_cols = ['Electronics', 'Clothing', 'Furniture', 'Food']
stats = df[numeric_cols].agg(['mean', 'std', 'min', 'max'])

print('--- Descriptive Statistics ---')
print(f'{"Category":<12} {"Mean":>10} {"Std":>10} {"Min":>10} {"Max":>10}')
for col in numeric_cols:
    m  = stats.loc['mean', col]
    s  = stats.loc['std',  col]
    mn = stats.loc['min',  col]
    mx = stats.loc['max',  col]
    print(f'{col:<12} {m:>10.1f} {s:>10.1f} {mn:>10.1f} {mx:>10.1f}')

```

    --- Descriptive Statistics ---
    Category      Mean       Std       Min       Max
    Electronics  59350.0  13986.5   45200.0   78300.0
    Clothing     16125.0   3909.3   12300.0   21500.0
    Furniture    31250.0   3047.5   28400.0   35600.0
    Food         11225.0   1521.0    9800.0   13400.0
    

## 4. Key Findings

Based on the analysis we can highlight the following:

- **Electronics** is the largest revenue driver, growing **73%** from Q1 to Q4.
- **Clothing** shows strong seasonal uplift in Q4, likely driven by holiday demand.
- **Furniture** had a slight dip in Q3 before recovering.
- **Food** exhibits the most stable trajectory with consistent quarter-on-quarter growth.

### Markdown Table Example

| Category    | Q1 → Q4 Growth | Comment                     |
|-------------|----------------|-----------------------------|
| Electronics | +73 %          | Strongest growth             |
| Clothing    | +75 %          | Holiday demand spike         |
| Furniture   | +25 %          | Q3 dip, recovered strongly   |
| Food        | +37 %          | Steady, resilient category   |


## 5. Error Handling Example

The cell below intentionally raises an exception to demonstrate how the renderer
displays Python errors in the PDF output.



```python
# Intentional error for demonstration
df['NonExistentColumn']

```


    Traceback (most recent call last):

      File "<ipython-input-5>", line 1, in <module>

        df['NonExistentColumn']

    KeyError: 'NonExistentColumn'


## 6. Conclusion

The quarterly sales data reveals strong overall growth, with Electronics and Clothing
leading the pack.  Future analysis should incorporate:

1. Customer segmentation data
2. Regional breakdowns
3. Year-over-year comparisons

---

*Report generated automatically by **nb2pdf** — AI-Powered Notebook to PDF Converter.*

