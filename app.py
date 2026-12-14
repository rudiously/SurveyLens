
import streamlit as st
import pandas as pd
import json
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="SurveyLens",
    page_icon="📊",
    layout="wide"
)

# Dashboard heading
st.title("📊 SurveyLens")
st.subheader("Public Survey & Opinion Data Explorer")

st.write(
    "Explore survey responses, discover patterns, "
    "and predict developer experience levels using Machine Learning."
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "survey_clean.csv"
MODEL_PATH = BASE_DIR / "models" / "experience_model.pkl"
METRICS_PATH = BASE_DIR / "models" / "metrics.json"

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# Dataset overview
st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Responses", f"{len(df):,}")

with col2:
    st.metric("Total Features", len(df.columns))

with col3:
    st.metric("Experience Categories", df["ExperienceLevel"].nunique())

st.success("SurveyLens dashboard loaded successfully!")

# Sidebar filters
st.sidebar.header("Filter Survey Responses")

selected_country = st.sidebar.multiselect(
    "Select Country",
    options=sorted(df["Country"].dropna().unique()),
    default=[]
)

selected_employment = st.sidebar.multiselect(
    "Select Employment Type",
    options=sorted(df["Employment"].dropna().unique()),
    default=[]
)

selected_age = st.sidebar.multiselect(
    "Select Age Group",
    options=sorted(df["Age"].dropna().unique()),
    default=[]
)

# Apply filters
filtered_df = df.copy()

if selected_country:
    filtered_df = filtered_df[
        filtered_df["Country"].isin(selected_country)
    ]

if selected_employment:
    filtered_df = filtered_df[
        filtered_df["Employment"].isin(selected_employment)
    ]

if selected_age:
    filtered_df = filtered_df[
        filtered_df["Age"].isin(selected_age)
    ]

# Filtered results
st.header("Filtered Survey Results")
st.metric("Responses After Filtering", f"{len(filtered_df):,}")

st.dataframe(
    filtered_df[
        ["Country", "Employment", "Age", "EdLevel", "ExperienceLevel"]
    ],
    use_container_width=True
)

# Dynamic Data Visualizations
st.header("Survey Insights & Visualizations")

if filtered_df.empty:
    st.warning("No responses match the selected filters.")
else:
    col1, col2 = st.columns(2)

    # Experience Level Distribution
    with col1:
        st.subheader("Experience Level Distribution")

        experience_counts = (
            filtered_df["ExperienceLevel"]
            .value_counts()
        )

        st.bar_chart(experience_counts)

    # Education Level Distribution
    with col2:
        st.subheader("Education Level Distribution")

        education_counts = (
            filtered_df["EdLevel"]
            .value_counts()
        )

        st.bar_chart(education_counts)

# Machine Learning Model Performance
st.header("Machine Learning Model Performance")

# Load model evaluation metrics
with open(METRICS_PATH, "r") as file:
    metrics = json.load(file)

st.caption(
    "Random Forest model trained on the 1,393 usable records "
    "from the Week 4 dataset."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Model Accuracy",
        f"{metrics['accuracy'] * 100:.2f}%"
    )

with col2:
    st.metric(
        "Training Records",
        f"{metrics['training_records']:,}"
    )

with col3:
    st.metric(
        "Testing Records",
        f"{metrics['testing_records']:,}"
    )

# Classification report
st.subheader("Classification Report")

report = metrics["classification_report"]

report_df = pd.DataFrame(report).transpose()
st.dataframe(
    report_df.round(2),
    use_container_width=True
)

# Confusion matrix
st.subheader("Confusion Matrix")

confusion_df = pd.read_csv(
    BASE_DIR / "models" / "confusion_matrix.csv",
    index_col=0
)

fig, ax = plt.subplots(figsize=(7, 4))

sns.heatmap(
    confusion_df,
    annot=True,
    fmt="d",
    cmap="Blues",
    ax=ax
)

ax.set_xlabel("Predicted Experience Level")
ax.set_ylabel("Actual Experience Level")

st.pyplot(fig)
plt.close(fig)

# Interactive Experience Level Prediction
st.header("Predict Developer Experience Level")

st.write(
    "Enter the developer's details below to predict "
    "their experience category using Machine Learning."
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# Prediction form
with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        age = st.selectbox(
            "Age Group",
            sorted(df["Age"].unique())
        )

        education = st.selectbox(
            "Education Level",
            sorted(df["EdLevel"].unique())
        )

        employment = st.selectbox(
            "Employment Type",
            sorted(df["Employment"].unique())
        )

    with col2:
        remote_work = st.selectbox(
            "Remote Work Preference",
            sorted(df["RemoteWork"].unique())
        )

        organization = st.selectbox(
            "Organization Size",
            sorted(df["OrgSize"].unique())
        )

    predict_button = st.form_submit_button(
        "Predict Experience Level"
    )

# Make prediction
if predict_button:

    input_data = pd.DataFrame([{
        "Age": age,
        "EdLevel": education,
        "Employment": employment,
        "RemoteWork": remote_work,
        "OrgSize": organization
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    st.success(
        f"Predicted Experience Level: {prediction}"
    )

    # Prediction probabilities
    probabilities = model.predict_proba(input_data)[0]

    probability_df = pd.DataFrame({
        "Experience Level": model.classes_,
        "Probability (%)": probabilities * 100
    })

    st.subheader("Prediction Confidence")

    st.bar_chart(
        probability_df.set_index("Experience Level")
    )

# Export Filtered Survey Data
st.header("Download Survey Data")

st.write(
    "Download the survey responses matching your selected filters."
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="surveylens_filtered_data.csv",
    mime="text/csv"
)
