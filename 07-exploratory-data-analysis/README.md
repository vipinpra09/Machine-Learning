# Exploratory Data Analysis in Machine Learning

A complete beginner-to-advanced EDA module for the Machine Learning repository. The notebooks use the **Student Performance Factors** dataset for repeated practice and build toward a full student-performance EDA project.

## Learning objectives

By the end you should be able to:

- Inspect an unfamiliar dataset safely and build a data dictionary.
- Calculate and interpret descriptive statistics.
- Choose univariate, bivariate and multivariate plots by variable type.
- Explain distributions, skewness, kurtosis, correlation and outliers.
- Investigate missingness and suspicious values without hiding them.
- Use pandas, NumPy, Matplotlib, Seaborn, SciPy and scikit-learn in an EDA workflow.
- Turn observations into cautious, reproducible ML decisions.
- Communicate conclusions with counts, statistics, plots and limitations.

## Notebook sequence

| Notebook | Main topic |
|---|---|
| [00 · EDA Introduction](00_EDA_Introduction.ipynb) | EDA meaning, workflow, EDA vs cleaning/preprocessing, ML role |
| [01 · Understanding Datasets](01_Understanding_Datasets.ipynb) | Loading CSV/Excel/JSON, structure, dtypes, cardinality, memory |
| [02 · Descriptive Statistics](02_Descriptive_Statistics.ipynb) | Mean, median, mode, IQR, variance, percentiles, skewness, kurtosis |
| [03 · Univariate Analysis](03_Univariate_Analysis.ipynb) | Histograms, KDE, boxplots, countplots, distribution interpretation |
| [04 · Bivariate Analysis](04_Bivariate_Analysis.ipynb) | Scatter, line, bar, grouped distributions, crosstabs |
| [05 · Multivariate Analysis](05_Multivariate_Analysis.ipynb) | Pairplots, hue, grouped analysis, facets, interactions |
| [06 · Correlation Analysis](06_Correlation_Analysis.ipynb) | Covariance, Pearson, Spearman, heatmaps, causation caveats |
| [07 · Data Distribution](07_Data_Distribution.ipynb) | Normal, uniform, skewed distributions, transformations, Q-Q plots |
| [08 · Outlier Detection](08_Outlier_Detection.ipynb) | IQR, z-score, MAD, impact and treatment decisions |
| [09 · Advanced Visualizations](09_Advanced_Visualizations.ipynb) | Violin, swarm, jointplot, FacetGrid, regression and customization |
| [10 · Practical EDA](10_EDA_Using_Pandas_Seaborn.ipynb) | Complete reusable EDA workflow |
| [11 · Mini Project](11_EDA_Mini_Project.ipynb) | End-to-end Student Performance Factors investigation |

Every notebook includes learning objectives, theory, formulas where relevant, executable code, expected-output explanations, visualizations, mistakes and solutions, exercises, interview questions with answers, and key takeaways.

## Prerequisites

- Python fundamentals: variables, functions, lists, dictionaries and loops
- Basic pandas and NumPy familiarity
- Basic statistics is helpful but taught from intuition in the notebooks
- No prior machine-learning modelling is required

Recommended repository preparation: complete `01-python-basics/` and `03-numpy/` first, then use this module before building models.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install numpy pandas matplotlib seaborn scipy scikit-learn openpyxl jupyter
jupyter notebook
```

The notebooks use:

- **NumPy** — numerical arrays and simulations
- **Pandas** — tabular loading, profiling, grouping and reshaping
- **Matplotlib** — chart construction and publication control
- **Seaborn** — statistical visualizations
- **SciPy** — skewness, kurtosis, Q-Q plots and statistical utilities
- **Scikit-learn** — relevant ML-oriented validation/preprocessing context
- **openpyxl** — Excel demonstration

## Dataset

The module includes `data/StudentPerformanceFactors.csv`, approximately 6,607 rows × 20 columns, containing study habits, attendance, school environment, family context and `Exam_Score`.

- Source record: [Zenodo — Student Performance Factors](https://zenodo.org/records/18338186)
- DOI: [10.5281/zenodo.18338186](https://doi.org/10.5281/zenodo.18338186)
- Licence: **CC-BY 4.0**
- Original public listing: [Kaggle — Student Performance Factors](https://www.kaggle.com/datasets/ayeshaseherr/student-performance)

The dataset is observational. Its relationships are descriptive and do not prove that changing a student's behaviour causes a score change. Notebook 11 documents this limitation and specifically investigates missing values and the domain-suspicious `Exam_Score` maximum above 100.

## Running in Google Colab

Each notebook contains an **Open in Colab** badge. Click it and run the first cell. If the local dataset is not present, the setup cell clones this repository and resolves the CSV from `data/`. Images are referenced through relative paths, so diagrams render on GitHub and Colab.

```python
# Local execution from this directory
jupyter notebook
```

The notebooks use deterministic seeds where sampling is needed. API/network access is not required: the EDA module operates on the bundled dataset and original local diagrams.

## Images and diagrams

The `images/` folder contains original diagrams generated with Matplotlib for this module. They explain histogram anatomy, boxplots, pairplots, hue/facets, correlation, causation, distributions and Q-Q plots. They are not a substitute for the code-generated charts: each notebook creates actual EDA visualizations from the dataset as well.

Subfolders:

- `images/univariate/`
- `images/bivariate/`
- `images/multivariate/`
- `images/correlation/`
- `images/distributions/`

## Suggested study method

1. Read the objective and theory cells.
2. Run each code cell and inspect the output rather than only reading it.
3. Write down three observations and one limitation after every major plot.
4. Attempt the exercises before reading the interview answers.
5. Re-run notebook 11 after changing one analysis question of your own.
6. Before modelling, use notebook 10's workflow and keep raw data untouched.

## Learning outcome

After finishing this module, you should be able to take a new tabular dataset and produce a professional EDA report that answers: what is the data, what is wrong with it, what patterns are present, what assumptions are unsafe, and what should happen next in the ML pipeline.
