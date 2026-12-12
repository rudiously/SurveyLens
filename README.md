# SurveyLens – Public Survey & Opinion Data Explorer

A beginner-friendly Exploratory Data Analysis (EDA) project using Python, Pandas and Matplotlib to explore the Stack Overflow Developer Survey 2025 dataset.

## Project Overview

SurveyLens explores developer demographics, educational backgrounds, employment patterns, professional experience, AI tool adoption and annual compensation using a public developer survey dataset.

The project demonstrates fundamental data science techniques, including data loading, data inspection, missing-value analysis, categorical analysis, grouping and data visualization.

## Dataset Information

- **Dataset:** Stack Overflow Developer Survey 2025
- **Source:** [Official Stack Overflow Developer Survey](https://survey.stackoverflow.co/)
- **Repository:** [Stack Exchange Survey GitHub](https://github.com/StackExchange/Survey/tree/main/packages/archive/2025)
- **Sample Size:** 5,000 respondents
- **Features:** 172 columns
- **Format:** CSV

The project uses a 5,000-row sample of the survey responses for exploratory analysis.

## Technologies Used

- Python
- Pandas – Data manipulation and analysis
- NumPy – Numerical operations
- Matplotlib – Data visualization
- Google Colab – Notebook environment

## Project Objectives

1. Load and explore a public developer survey dataset.
2. Understand dataset structure and statistical characteristics.
3. Analyse categorical responses using `value_counts()`.
4. Identify missing values using `isnull().sum()`.
5. Compare numerical variables across categories using `groupby()`.
6. Visualize important patterns using bar charts.
7. Summarize findings through data-driven observations.

## Analysis Performed

### 1. Dataset Exploration
- Inspected the first five records using `head()`.
- Examined column types and non-null values using `info()`.
- Generated statistical summaries using `describe()`.
- Identified dataset dimensions using `shape`.

### 2. Demographic Analysis
- Analysed developer age distribution.
- Examined educational qualification patterns.
- Explored employment categories.

### 3. Missing Value Analysis
Used Pandas `isnull().sum()` to identify missing values and understand data completeness.

### 4. AI Tool Adoption
Analysed reported AI tools and identified the most frequently mentioned tool in the sample.

### 5. Compensation Analysis
Used `groupby()` and median calculations to compare annual compensation across age categories.

### 6. Data Visualization
Created bar charts to visualize developer age distribution, education patterns and AI tool usage.

## Key Findings

Based on the analysis of the 5,000-row sample:

- **Age Distribution:** The 25–34 age group was the largest, with 1,516 respondents (30.32%).
- **Education:** Bachelor's degree holders formed the largest educational category, with 2,067 respondents (41.34%).
- **AI Adoption:** ChatGPT was the most frequently reported AI tool, with 959 mentions.
- **Compensation:** The 55–64 age group had the highest median annual compensation among respondents who disclosed their age, at $116,014.50. The 18–24 age group had a median of $29,758.

*Note: These findings describe the selected sample and should not be interpreted as exact estimates for the entire developer population.*

## Project Structure

```text
SurveyLens/
│
├── SurveyLens_Week1.ipynb
├── README.md
│
└── visualizations/
    ├── age_distribution.png
    ├── education_distribution.png
    └── ai_tool_adoption.png
```

*The visualizations folder is optional.*

## How to Run the Project

### Option 1: Google Colab (Recommended)

1. Open [Google Colab](https://colab.research.google.com/).
2. Upload `SurveyLens_Week1.ipynb`.
3. Download the survey dataset from the official source.
4. Upload `results.csv` when prompted by the notebook.
5. Run all cells from top to bottom.

### Option 2: Run Locally

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/SurveyLens.git
cd SurveyLens
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib jupyter
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open `SurveyLens_Week1.ipynb` and execute the cells.

## Learning Outcomes

Through this project, I gained practical experience in:

- Loading and inspecting real-world datasets.
- Performing exploratory data analysis.
- Analysing categorical and numerical variables.
- Identifying missing data.
- Applying Pandas aggregation and grouping operations.
- Creating meaningful visualizations.
- Communicating insights through data-driven findings.

## Conclusion

SurveyLens demonstrates the application of fundamental Python data science techniques to a real-world public survey dataset. It provided practical experience in data exploration, statistical summarization and visualization while identifying meaningful patterns in developer demographics, compensation and AI adoption.

## Internship Milestone

**Program:** SkillMe – Remote Data Science Internship  
**Milestone:** Week 1 – Public Survey & Opinion Data Explorer  
**Project:** SurveyLens

---

*Built with Python, Pandas and Matplotlib.*