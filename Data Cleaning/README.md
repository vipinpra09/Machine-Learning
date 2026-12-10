# Data Cleaning — Complete Learning Module

A comprehensive, beginner-to-advanced **Data Cleaning** module for Machine Learning, written in clean **Google Colab / Jupyter Notebook** style. Every code cell is immediately followed by a detailed Markdown explanation covering *what* the code does, *why* it is used, key parameters, output interpretation, and ML relevance.

---

## Learning Sequence

| # | Notebook | Key Topics Covered |
| :---: | :--- | :--- |
| **00** | [`00_Introduction_to_Data_Cleaning.ipynb`](00_Introduction_to_Data_Cleaning.ipynb) | What is data cleaning, 5 data quality dimensions, cleaning vs. preprocessing, workflow, GIGO impact on Linear Regression |
| **01** | [`01_Identifying_Data_Problems.ipynb`](01_Identifying_Data_Problems.ipynb) | `shape`, `info()`, `describe()`, `nunique()`, detecting nulls, duplicates, bad dtypes, inconsistent text, and outliers |
| **02** | [`02_Handling_Missing_Values.ipynb`](02_Handling_Missing_Values.ipynb) | `NaN`/`None`/`NaT`, MCAR/MAR/MNAR, dropping thresholds, mean/median/mode, `ffill`/`bfill`/interpolation, missing indicators, `SimpleImputer` |
| **03** | [`03_Handling_Duplicates.ipynb`](03_Handling_Duplicates.ipynb) | `duplicated()`, `drop_duplicates()`, `keep='first'`/`'last'`/`False`, exact vs. partial duplicates, business logic |
| **04** | [`04_Handling_Inconsistent_Data.ipynb`](04_Handling_Inconsistent_Data.ipynb) | Whitespace & casing, `.str` methods, `.replace()`, typos, mixed date formats, regex currency/unit cleaning |
| **05** | [`05_Data_Type_Conversion.ipynb`](05_Data_Type_Conversion.ipynb) | Pandas dtypes, `astype()`, `pd.to_numeric()`, `pd.to_datetime()`, `errors="coerce"`, `category` memory optimization |
| **06** | [`06_Handling_Outliers.ipynb`](06_Handling_Outliers.ipynb) | Boxplots, IQR fences, Z-score, removal vs. capping/clipping, Winsorization, `np.log1p()`, when NOT to remove outliers |
| **07** | [`07_Data_Validation.ipynb`](07_Data_Validation.ipynb) | Range, type, null, uniqueness, categorical & logical consistency checks, Pandas `assert`, `sklearn.utils.validation` |
| **08** | [`08_Advanced_Data_Cleaning.ipynb`](08_Advanced_Data_Cleaning.ipynb) | Large datasets (`chunksize`, downcasting), `str.extract()`, timezones/dates, rare categories, preventing data leakage with `Pipeline` |
| **09** | [`09_Data_Cleaning_Mini_Project.ipynb`](09_Data_Cleaning_Mini_Project.ipynb) | End-to-end real-world cleaning project on **Student Performance Factors** (`6,607` rows × `20` cols) with before/after & ML baseline |

---

## Prerequisites & Required Libraries

- **Prerequisites:** Basic Python (`01-python-basics/`), NumPy (`03-numpy/`), Pandas (`04-pandas/`), Matplotlib (`05-matplotlib/`), and Seaborn (`06-seaborn/`).
- **Required Python Libraries:**
  - `numpy`
  - `pandas`
  - `matplotlib`
  - `seaborn`
  - `scipy`
  - `scikit-learn`

### Running in Google Colab or Locally

You can open any notebook directly in **Google Colab** (all public datasets are loaded via direct URLs or built-in Seaborn datasets), or run locally:

```bash
pip install numpy pandas matplotlib seaborn scipy scikit-learn jupyter
jupyter notebook
```

---

## Datasets Used

- **Student Performance Factors (`stu_per1`):** 6,607 rows × 20 columns — Kaggle Student Performance Factors dataset (`https://raw.githubusercontent.com/hsmanik/Student_performance_factors/main/StudentPerformanceFactors.csv`).
- **Titanic & Tips:** Built-in Seaborn datasets (`sns.load_dataset("titanic")`, `sns.load_dataset("tips")`).

## Visual Assets & Attributions

All educational diagrams in [`images/`](images/) are openly licensed from Wikimedia Commons:
- `images/data_cleaning_workflow/data_cleaning_workflow.png` — [Open Data Quality Cleansing Framework](https://commons.wikimedia.org/wiki/File:Open_Data_Quality_Cleansing_Framework.png) by Dewald Jacobs (CC BY-SA 3.0).
- `images/data_cleaning_workflow/etl_data_cleaning_pipeline.jpg` — [Conventional ETL Diagram](https://commons.wikimedia.org/wiki/File:Conventional_ETL_Diagram.jpg) by Remyrosenbaum (CC BY-SA 4.0).
- `images/data_quality/data_quality_cleansing_monitoring.png` — [Open Data Quality Cleansing and Monitoring Pattern](https://commons.wikimedia.org/wiki/File:Open_Data_Quality_Cleansing_and_Monitoring_Pattern.png) by Dewald Jacobs (CC BY-SA 3.0).
- `images/data_quality/data_validation_reconciliation.jpg` — [Scheme reconciliation.jpg](https://commons.wikimedia.org/wiki/File:Scheme_reconciliation.jpg) by Robcha (CC BY 3.0).
- `images/missing_values/imputation_diagram.jpg` — [Imputation.jpg](https://commons.wikimedia.org/wiki/File:Imputation.jpg) by Mjanson srf (CC BY-SA 3.0).
- `images/duplicates/data_deduplication.png` — [Data Deduplication.png](https://commons.wikimedia.org/wiki/File:Data_Deduplication.png) by ThomasMikael (CC BY-SA 3.0).
- `images/outliers/boxplot_iqr_outliers.png` — [Box plot with interquartile range and outliers](https://commons.wikimedia.org/wiki/File:Box_plot_with_interquartile_range_and_outliers.svg) by Derek Jansen, Grad Coach (CC BY 4.0).
- `images/outliers/standard_deviation_zscore.png` — [Standard deviation diagram](https://commons.wikimedia.org/wiki/File:Standard_deviation_diagram.svg) by M. W. Toews (CC BY 2.5).
