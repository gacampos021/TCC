# TCC

## Data Quality: Challenges of Knowledge Extraction in Multi-Source Data Integration

Undergraduate thesis (TCC) developed at IBILCE/UNESP, advised by Prof. Dr. Adriana Barbosa Santos.

---

### Overview

This project investigates how poor data quality impacts Business Intelligence (BI) indicators in environments with multiple integrated data sources. The study was conducted on real data from the Brazilian Football Championship Serie A (2020–2023), collected from three distinct public repositories (Kaggle, GitHub, and basedosdados.org), and structured in three main stages: integration, noise simulation, and AI-assisted data cleaning.

---

### Core Concepts

- **Data Quality (DQ)** — evaluated across the dimensions of accuracy, completeness, consistency, and uniqueness, following the ISO/IEC 25012 standard
- **KDD (Knowledge Discovery in Databases)** — paradigm guiding the entire pipeline, from data selection to decision-making
- **ETL (Extract, Transform, Load)** — process of integrating heterogeneous sources into a consolidated dataset
- **KPIs (Key Performance Indicators)** — performance indicators extracted via an interactive dashboard for tactical and strategic analysis
- **TDQM (Total Data Quality Management)** — continuous cycle of definition, measurement, analysis, and improvement of data quality

---

### Techniques

- **Multi-source integration and equalization** — type standardization, column renaming, and integration ID generation via key-attribute concatenation
- **Controlled synthetic noise simulation** — four noise types (missing data, duplicates, lack of standardization, and typographical errors) at four intensities (5%, 10%, 20%, and 40%), generating 16 experimental scenarios
- **KNN with TF-IDF and n-grams** (via PolyFuzz) — clustering-based approach for automatic correction of typographical errors in text fields
- **Generative imputation with GAIN** (Generative Adversarial Imputation Nets) — filling missing numerical data while preserving the original statistical distribution
- **LLM-assisted standardization** — use of large language models to map text variations (team names, coaches, stadiums) and automatically generate correction dictionaries
- **Interactive dashboard for analysis** — with filters by team, time period, opponent, and match metrics

---

### Technologies & Tools

| Category | Tools |
|---|---|
| Language | Python |
| Data manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn, PolyFuzz (KNN + TF-IDF) |
| Generative AI | GAIN (GAN for tabular data imputation) |
| Language Models | LLMs (text standardization and DQ metric assessment) |
| Visualization | Interactive dashboard with dynamic filters |
| Data sources | Kaggle, GitHub, basedosdados.org |

---

### Key Findings

- Duplicate noise primarily distorts volume-based indicators (total goals, shots, cards), while missing data and text inconsistencies cause information loss during filtering and segmentation
- The GAIN model achieved 100% effectiveness in filling missing numerical fields
- LLMs showed high efficiency in standardizing team and stadium names, with limitations on lesser-known coach names
- KNN-based correction reduced typographical errors to residuals between 1% and 7.1% depending on the initial noise level
