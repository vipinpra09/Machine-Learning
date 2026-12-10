# Data Gathering in Machine Learning

A complete, beginner-to-advanced learning module on **how data actually gets collected** for
machine learning projects — before cleaning, before feature engineering, before any model
exists.

Every notebook in this folder is executable from top to bottom, works in Google Colab or local
Jupyter, and doubles as long-term study material rather than a tutorial you read once.

---

## Why this module exists

Most machine learning courses start at `model.fit()`. In practice, the work that decides whether
a project succeeds happens long before that: deciding what data you need, finding out which
system holds it, extracting it without breaking anything, and proving that what you collected is
what you think it is.

A model trained on wrong data fails **silently and confidently**. That is the specific problem
this module is designed to prevent.

---

## Learning objectives

By the end of this module you will be able to:

1. **Explain** what data gathering is, how it differs from collection, acquisition and
   generation, and where it sits in the ML lifecycle.
2. **Classify** any dataset along three axes — structural family, measurement type, container
   type — and predict its failure modes from that classification.
3. **Evaluate** a data source before building on it: coverage, grain, freshness, schema
   stability, reliability, licence, cost.
4. **Read** CSV and Excel files correctly, including delimiters, encodings, BOMs, dtypes,
   nullable integers and encoding failures.
5. **Extract** records from relational databases with SQL, `sqlite3` and SQLAlchemy — including
   safe joins, aggregation before joining, and parameterised queries.
6. **Scrape** web pages responsibly: `requests` + BeautifulSoup, resilient selectors,
   pagination, rate limits, and the legal/ethical boundary.
7. **Consume** REST APIs properly: status codes, authentication, pagination, retries with
   backoff, rate limiting and caching.
8. **Flatten** nested JSON into tables deliberately, choosing a grain and detecting silent row
   loss.
9. **Combine** multiple real-world sources into one analysis-ready table, with correct alignment
   of grain, key, clock and units.
10. **Apply** the discipline: validation, privacy, licensing, security, bias checks,
    reproducibility, and documentation via data cards and manifests.

---

## Prerequisites

| Requirement | Level needed |
|---|---|
| Python | Comfortable with functions, lists, dicts, loops, f-strings |
| pandas | Basic DataFrame creation, filtering, `groupby` |
| NumPy | Basic array operations |
| Command line | Running `pip install`, navigating folders |
| Machine learning | None required — this module is upstream of modelling |

If you are new to pandas, work through the **NumPy** and **Python Basics** folders in this
repository first.

---

## Notebook index

| # | Notebook | What it covers |
|---|---|---|
| 01 | [Introduction to Data Gathering](01_Introduction_to_Data_Gathering.ipynb) | Meaning, terms, lifecycle, ML pipeline position, first end-to-end demo |
| 02 | [Types of Data](02_Types_of_Data.ipynb) | Structured / semi-structured / unstructured, measurement scales, containers, dtypes |
| 03 | [Data Sources](03_Data_Sources.ipynb) | Primary/secondary, internal/external, public datasets, source evaluation & licensing |
| 04 | [Collecting Data from CSV and Excel](04_Collecting_Data_from_CSV_and_Excel.ipynb) | Every `read_csv` parameter that matters, encodings, Excel sheets, chunking |
| 05 | [Collecting Data from Databases](05_Collecting_Data_from_Databases.ipynb) | SQL extraction, SQLite, SQLAlchemy, join cardinality, window functions |
| 06 | [Web Scraping](06_Web_Scraping.ipynb) | HTML/DOM, `requests`, BeautifulSoup, selectors, pagination, robots.txt & ethics |
| 07 | [APIs for Data Gathering](07_APIs_for_Data_Gathering.ipynb) | REST, HTTP methods & status codes, auth, pagination, retries, rate limits, clients |
| 08 | [Collecting Data from JSON](08_Collecting_Data_from_JSON.ipynb) | Nested JSON, `json_normalize`, `explode`, grain decisions, schema drift |
| 09 | [Real-World Data Collection](09_Real_World_Data_Collection.ipynb) | Weather, finance, government, health, surveys; combining sources |
| 10 | [Data Gathering Best Practices](10_Data_Gathering_Best_Practices.ipynb) | Quality, validation, privacy, licensing, security, bias, reproducibility |
| 11 | [Data Gathering Mini Project](11_Data_Gathering_Mini_Project.ipynb) | Complete end-to-end weather collection project |
| 12 | [Exercise Solutions](12_Exercise_Solutions.ipynb) | Worked solutions to all 121 exercises |

Each notebook ends with **5 conceptual questions, 3 coding exercises, 2 real-world scenarios and
1 mini challenge**. Solutions are kept separate in notebook 12 so you attempt the work first.

---

## Recommended learning sequence

```text
01 Introduction        ← the mental model
   ↓
02 Types of Data       ← what you are collecting
   ↓
03 Data Sources        ← where it comes from
   ↓
04 CSV & Excel ─┐
05 Databases    ├─ the three workhorse channels (do all three)
06 Web Scraping ┘
   ↓
07 APIs                ← the preferred machine channel
   ↓
08 JSON                ← the format everything speaks
   ↓
09 Real World          ← combining sources
   ↓
10 Best Practices      ← the discipline
   ↓
11 Mini Project        ← put it all together
   ↓
12 Solutions           ← check your work
```

**Suggested pace:** one notebook per sitting, with the exercises attempted before opening the
solutions. The whole module is roughly 12–16 hours of focused work.

If you only have two hours: read **01**, **02** and **10**, and run the cells. That gives you the
model and the checklist, which cover most of the practical value.

---

## Required Python libraries

| Library | Used for | Notebooks |
|---|---|---|
| `numpy` | Arrays, numeric work, synthetic data | 01–11 |
| `pandas` | Every table operation | 01–12 |
| `requests` | HTTP: APIs and scraping | 06, 07, 09, 11 |
| `beautifulsoup4` | HTML parsing | 06 |
| `lxml` | Faster HTML/XML parser, `read_html` | 06 |
| `sqlalchemy` | Database engines and portable SQL | 05 |
| `matplotlib` | Diagrams and charts | 09, 11 |
| `seaborn` | Optional: statistical plots | (optional) |
| `openpyxl` | Reading/writing `.xlsx` | 04 |
| `json`, `sqlite3`, `hashlib`, `urllib` | Standard library — already available | various |

Everything runs on **Python 3.10+**. Tested on Python 3.12 with pandas 3.x and NumPy 2.x.

---

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/vipinpra09/Machine-Learning.git
cd Machine-Learning/02-data-gathering

# 2. Create an environment (recommended)
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install numpy pandas requests beautifulsoup4 lxml sqlalchemy matplotlib openpyxl jupyter

# 4. Launch
jupyter notebook
```

Or install everything in one line:

```bash
pip install numpy pandas requests beautifulsoup4 lxml sqlalchemy matplotlib openpyxl jupyter
```

### Verifying the install

```python
import numpy, pandas, requests, bs4, sqlalchemy, matplotlib, openpyxl
print("all imports OK")
```

---

## Running in Google Colab

Every notebook starts with an **Open in Colab** badge.

1. Click the badge at the top of any notebook (or open it from GitHub and change `github.com` to
   `colab.research.google.com`).
2. Run the **first cell** — it clones this repository and copies the `assets/` folder so the
   diagrams render.
3. Run the rest of the notebook top to bottom.

The first cell also creates a `sample_data/` folder. All generated files go there and are never
committed to the repository.

### Offline behaviour

Cells that call external APIs or websites are written to **degrade gracefully**: if the network
is unavailable, they fall back to synthetic data with the same shape, so the parsing and
validation logic still runs. If a live source was used, the manifests in notebooks 09 and 11
record it.

---

## Assets and diagrams

All diagrams in `assets/` are **original work**, drawn programmatically with matplotlib for this
module. There are no third-party images, so there is no attribution or licensing burden, and no
external URLs to break.

| File | Used in | Shows |
|---|---|---|
| `data_gathering_workflow.png` | 01 | The five-stage gathering loop |
| `ml_data_lifecycle.png` | 01 | Where gathering sits in the ML lifecycle |
| `data_types.png` | 02 | Structured / semi-structured / unstructured |
| `data_sources.png` | 03 | Source matrix and access channels |
| `csv_excel_workflow.png` | 04 | File → parser → DataFrame → checks |
| `database_workflow.png` | 05 | Python ↔ SQLAlchemy ↔ DBMS ↔ DataFrame |
| `web_scraping_workflow.png` | 06 | The scraping pipeline |
| `api_architecture.png` | 07 | Request/response lifecycle and status classes |
| `json_structure.png` | 08 | Nested tree vs. flat table |
| `data_collection_pipeline.png` | 03, 09 | Aligning and joining multiple sources |
| `data_quality_dimensions.png` | 10 | The six quality dimensions |

Notebooks reference them with **relative paths** (`assets/...`), so they render on GitHub and in
a local Jupyter install. In Colab, the setup cell fetches the folder automatically.

---

## What you will build

Alongside the reading, you will produce working artefacts:

- A validated student-marks dataset with explicit dtypes and a quarantine table
- A SQLite school database with a students/scores/attendance schema and join audits
- A polite scraper with retries, pagination guards and rate limiting
- A reusable API client with auth, backoff and caching
- A JSON ingest routine that detects silent row loss
- A multi-source daily table (weather + FX + population) with a manifest
- A validation harness, a data card generator, and a k-anonymity check
- A complete weather collection project with nine validation checks and a provenance manifest

---

## Data ethics note

This module uses only public, non-personal, permissively licensed data:

- **Open-Meteo** — weather data, CC-BY-4.0
- **Frankfurter** — ECB exchange rates, MIT
- **World Bank Open Data** — CC-BY-4.0
- **REST Countries** — open API
- **quotes.toscrape.com / books.toscrape.com** — sites built explicitly for scraping practice

Where personal data appears in an example, it is synthetic. The privacy section (notebook 10)
explains why that boundary matters and how to work with real personal data lawfully.

---

## Learning outcomes

After completing this module you should be able to:

- Look at a new data source and say, within minutes, how to extract it, what will break, and
  whether you are allowed to use it.
- Write a collection script that fails loudly instead of silently, and can be re-run safely.
- Recognise the difference between "the code ran" and "the data is correct".
- Produce a dataset that someone else can trust, reproduce, and know the limits of.
- Explain to a non-technical stakeholder where a number came from.

That last one is the real skill. Most data problems are not technical — they are questions
nobody thought to ask.

---

## Related modules in this repository

| Folder | Topic |
|---|---|
| `01-python-basics/` | Core Python syntax, data structures, functions |
| `03-numpy/` | Array computing foundations for ML |
| `01-python-basics/` notebooks | `FileHandling.ipynb`, `ExceptionHandling.ipynb`, `Functions.ipynb`, `Lambda.ipynb` |

**Next logical module after this one:** data preparation and exploratory data analysis —
cleaning, imputation, encoding, scaling and feature construction, starting from the validated
tables and manifests this module produces.

---

## Licence and reuse

The notebooks and diagrams in this folder were written for this repository and may be used
freely for learning and teaching. Datasets fetched at run time remain subject to their own
licences, listed in each notebook and recorded in the generated manifests.
