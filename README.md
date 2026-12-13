# SurveyLens — Public Survey & Opinion Data Explorer

**A Python-based data analysis project exploring developer demographics, education, employment, compensation, and AI tool adoption.**

SurveyLens explores public developer survey data to identify patterns, understand respondent characteristics, and transform raw survey responses into analysis-ready data.

---

## Project Overview

SurveyLens uses the Stack Overflow Developer Survey 2025 to explore developer-related trends through data analysis, visualisation, data cleaning, and feature engineering.

The project is being developed incrementally as part of the **SkillMe Data Science Internship**.

### Objectives

- Explore developer demographics and professional backgrounds.
- Analyse education and employment distributions.
- Understand developer adoption of AI tools.
- Explore compensation patterns across age groups.
- Clean inconsistent categorical responses.
- Handle missing values and engineer meaningful features.
- Prepare datasets for further analysis.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Google Colab | Notebook development |
| Git & GitHub | Version control and project hosting |

---

## Week 1 — Exploratory Data Analysis (EDA)

**Objective:** Understand the structure, distributions, and patterns within the developer survey dataset.

### Tasks Completed

- Loaded and explored survey data using Pandas.
- Examined dataset shape, data types, descriptive statistics, and missing values.
- Analysed age and education distributions.
- Explored frequently reported AI tools.
- Compared median compensation across age groups.
- Created visualisations to communicate findings.

### Dataset

- Working sample: 5,000 responses.

### Key Findings

| Analysis | Observation |
|---|---|
| Largest age group | 25–34 years |
| Respondents aged 25–34 | 1,516 (30.32%) |
| Most common education level | Bachelor's degree |
| Bachelor's degree respondents | 2,067 (41.34%) |
| Most mentioned AI tool | ChatGPT |
| ChatGPT mentions | 959 |

### Visualisations

- Age distribution
- Education distribution
- Most popular AI tools
- Median compensation by age group

**Notebook:** `SurveyLens_Week1.ipynb`

---

## Week 2 — Data Cleaning & Feature Engineering

**Objective:** Clean survey responses, handle missing values, engineer new features, and prepare categorical variables for analysis.

### Tasks Completed

1. **Category Standardisation**
   - Used Pandas string operations such as `.str.strip()` and `.str.lower()`.
   - Applied mapping dictionaries to standardise selected country labels.
   - Compared unique category counts before and after cleaning.

2. **Missing Value Handling**
   - Examined missing values in selected categorical columns.
   - Used an `Unknown` category to preserve records with missing categorical responses.
   - Verified that selected cleaned columns contained zero missing values.

3. **Feature Engineering**
   - Created an `ExperienceLevel` feature using `pd.cut()`.

| Experience Level | Work Experience |
|---|---|
| Junior | 1–2 years |
| Mid | 3–5 years |
| Senior | 6+ years |
| Unknown | Missing experience data |

4. **One-Hot Encoding**
   - Applied `pd.get_dummies()` to:
     - Employment
     - EdLevel
     - RemoteWork

5. **Comparative Analysis**
   - Repeated Week 1 demographic and categorical comparisons using the cleaned dataset.

6. **Dataset Export & Validation**
   - Exported the cleaned dataset as CSV.
   - Reloaded the CSV and verified its shape and columns.

### Dataset Validation

| Metric | Result |
|---|---:|
| Working dataset rows | 1,408 |
| Original columns | 172 |
| Cleaned columns | 173 |
| Missing values in selected cleaned columns | 0 |
| CSV reload validation | Successful |

### Key Observation

The Country column retained 88 unique values after cleaning. The original values did not contain duplicate categories caused by inconsistent spacing or capitalisation, so the number of unique categories did not decrease.

**Notebook:** `SurveyLens_Week2.ipynb`

**Cleaned dataset:** `data/survey_clean.csv`

---

## Project Structure

```text
SurveyLens/
│
├── README.md
│
├── SurveyLens_Week1.ipynb
│
├── SurveyLens_Week2.ipynb
│
└── data/
    └── survey_clean.csv
```

---

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/rudiously/SurveyLens.git
```

2. Navigate into the project:

```bash
cd SurveyLens
```

3. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

4. Open the notebooks using Jupyter:

```bash
jupyter notebook
```

Alternatively, upload the notebooks to Google Colab and execute the cells.

---

## Repository

**GitHub:** https://github.com/rudiously/SurveyLens

---

## Internship

**Program:** SkillMe Data Science Internship

**Project:** SurveyLens — Public Survey & Opinion Data Explorer

This project is being developed through weekly practical assignments focused on Python, data analysis, data preprocessing, and feature engineering.

---

<<<<<<< HEAD
*Learning by exploring data, identifying patterns, and building practical data science skills.*
=======
*Learning by exploring data, identifying patterns, and building practical data science skills.*
>>>>>>> fd45081 (Add Week 3 grouped statistics and machine learning)
