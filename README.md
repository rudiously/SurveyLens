# 📊 SurveyLens — Public Survey & Opinion Data Explorer

SurveyLens is a data exploration and machine learning project that analyzes developer survey responses, identifies patterns in the data, and predicts developer experience levels using a Random Forest classifier.

The project combines data cleaning, exploratory data analysis, statistical analysis, machine learning and an interactive Streamlit dashboard.

## 🚀 Project Features

- **Survey Exploration:** Explore developer survey responses and dataset characteristics.
- **Data Cleaning:** Handle missing values, standardize categorical features and prepare data for analysis.
- **Feature Engineering:** Create experience-level categories from work experience.
- **Statistical Analysis:** Compare employment groups using grouped statistics and hypothesis testing.
- **Machine Learning:** Train and evaluate Logistic Regression and Random Forest classifiers.
- **Interactive Dashboard:** Explore survey responses using country, employment and age filters.
- **Visualizations:** View experience-level and education-level distributions.
- **Experience Prediction:** Predict a developer's experience category using an interactive form.
- **CSV Export:** Download filtered survey responses.

## 🗂️ Project Structure

```text
SurveyLens/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── survey_clean.csv
│
├── models/
│   ├── experience_model.pkl
│   ├── metrics.json
│   └── confusion_matrix.csv
│
├── SurveyLens_Week1.ipynb
├── SurveyLens_Week2.ipynb
└── SurveyLens_Week3.ipynb
```

## 📊 Dataset Overview

The dashboard uses the cleaned survey dataset containing:

- **Total responses:** 1,408
- **Features:** 173
- **Experience categories:** Junior, Mid, Senior and Unknown

The machine learning model excludes records with an Unknown experience category, leaving 1,393 records for model development.

**Dataset source:** Add the original dataset name and source URL here before publishing.

## 🔍 Project Workflow

### Week 1 — Explore a Survey Dataset

- Loaded and explored survey responses.
- Examined demographic and education distributions.
- Identified commonly reported developer tools.
- Performed initial exploratory data analysis.

### Week 2 — Clean Responses and Engineer Features

- Handled missing and unknown values.
- Cleaned selected categorical features.
- Created experience-level categories.
- Applied one-hot encoding to selected categorical variables.
- Exported the cleaned dataset.

### Week 3 — Analyse Patterns with Grouped Statistics and a Simple Model

- Compared work experience across employment groups.
- Employed developers had a median work experience of 13 years.
- Students had a median work experience of 1 year.
- Mann–Whitney U test indicated a statistically significant difference between the distributions (p < 0.001).
- Compared Logistic Regression and Random Forest classifiers.

Week 3 model comparison:

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Logistic Regression | 75.0% | 0.618 |
| Random Forest | 78.6% | 0.661 |

### Week 4 — Streamlit Dashboard and Write-Up

- Developed an interactive Streamlit dashboard.
- Added country, employment and age filters.
- Implemented dynamic survey visualizations.
- Integrated model evaluation metrics and a confusion matrix.
- Added an interactive experience-level prediction form.
- Added filtered CSV download functionality.

## 🤖 Machine Learning Model

The Week 4 deployment model uses a Random Forest classifier.

**Input features:**
- Age
- Education Level
- Employment Type
- Remote Work
- Organization Size

**Target variable:** ExperienceLevel

WorkExp is excluded from the predictors because it was used to derive the target category.

### Week 4 Model Performance

| Metric | Result |
|---|---:|
| Model | Random Forest |
| Accuracy | 80.29% |
| Training records | 1,114 |
| Testing records | 279 |
| Macro F1-score | 0.66 |
| Weighted F1-score | 0.82 |

Class-wise F1-scores:

| Experience Level | F1-score |
|---|---:|
| Junior | 0.67 |
| Mid | 0.42 |
| Senior | 0.90 |

The model performs best for Senior developers. Mid-level classification remains more challenging.

**Note:** Week 3 and Week 4 use different working datasets. Their model results are reported separately and should not be interpreted as a controlled performance improvement.

## 📈 Dashboard

The dashboard provides:

1. Dataset overview and summary metrics.
2. Interactive survey filters.
3. Experience-level distribution.
4. Education-level distribution.
5. Classification report.
6. Confusion matrix.
7. Interactive experience-level prediction.
8. Filtered survey CSV export.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rudiously/SurveyLens.git
cd SurveyLens
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Train the model

```bash
python train_model.py
```

This generates the model and evaluation files inside the `models/` directory.

### 4. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will be available locally at:

```text
http://localhost:8501
```

## 🛠️ Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Streamlit
- **Machine Learning:** Scikit-learn, Random Forest, Logistic Regression
- **Model Persistence:** Joblib
- **Development:** Jupyter Notebook, VS Code, Git, GitHub

## 🎯 Project Objective

SurveyLens demonstrates an end-to-end data science workflow, from raw survey exploration and data preparation to statistical analysis, machine learning and interactive deployment.

The project aims to make developer survey data easier to explore and interpret while demonstrating practical applications of data science and machine learning.

## 👨‍💻 Author

**Rudra Pratap Paghal**

GitHub: https://github.com/rudiously

Project Repository: https://github.com/rudiously/SurveyLens