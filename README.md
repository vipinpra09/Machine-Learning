# Machine Learning Study Repository

A structured collection of Python and machine-learning study notebooks, examples, and exercises.

## Learning path

1. `01-python-basics/` — Python syntax, data structures, functions, file handling, modules, recursion, and reusable scripts.
2. `02-data-gathering/` — Data sources, CSV/Excel, databases, APIs, JSON, web scraping, validation, and a mini project.
3. `03-numpy/` — NumPy arrays, vectorization, numerical operations, and performance.
4. `04-pandas/` — Series, DataFrames, filtering, transformation, and practice analyses.
5. `05-matplotlib/` — Matplotlib charts, styling, subplots, and practice exercises.
6. `06-seaborn/` — Statistical visualizations with Seaborn.
7. `07-exploratory-data-analysis/` — Descriptive statistics, distributions, univariate/bivariate/multivariate analysis, outlier detection, and an end-to-end EDA project.

Start with `01-python-basics/`, then continue through the numbered folders. Each folder keeps related notebooks and scripts together.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
jupyter notebook
```

The notebooks can also be opened directly in Google Colab. Generated data, caches, virtual environments, and notebook checkpoints are excluded from version control.

## Repository hygiene

- Notebook names describe the topic they cover.
- Duplicate content is kept only once.
- Assets stay beside the module that uses them.
- New learning material should be placed in the relevant numbered module.
