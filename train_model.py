
import json
from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


# --------------------------------------------------
# 1. Project paths and configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "survey_clean.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

FEATURES = [
    "Age",
    "EdLevel",
    "Employment",
    "RemoteWork",
    "OrgSize",
]

TARGET = "ExperienceLevel"


# --------------------------------------------------
# 2. Load and prepare dataset
# --------------------------------------------------

df = pd.read_csv(DATA_PATH)

print("Original dataset shape:", df.shape)

# Exclude records without a known target class
df = df[df[TARGET] != "Unknown"].copy()

X = df[FEATURES]
y = df[TARGET]

print("Dataset after removing Unknown:", df.shape)
print("\nTarget distribution:")
print(y.value_counts())


# --------------------------------------------------
# 3. Split into training and testing data
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# --------------------------------------------------
# 4. Preprocessing pipeline
# --------------------------------------------------

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            FEATURES,
        )
    ]
)


# --------------------------------------------------
# 5. Random Forest model
# --------------------------------------------------

random_forest = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_split=5,
    min_samples_leaf=2,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1,
)

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", random_forest),
    ]
)


# --------------------------------------------------
# 6. Train model
# --------------------------------------------------

print("\nTraining Random Forest model...")

model.fit(X_train, y_train)

print("Training completed!")


# --------------------------------------------------
# 7. Evaluate model
# --------------------------------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

report = classification_report(
    y_test,
    y_pred,
    output_dict=True,
    zero_division=0,
)

print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0,
    )
)


# --------------------------------------------------
# 8. Save confusion matrix
# --------------------------------------------------

class_labels = model.classes_

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=class_labels,
)

cm_df = pd.DataFrame(
    cm,
    index=class_labels,
    columns=class_labels,
)

cm_df.to_csv(MODEL_DIR / "confusion_matrix.csv")


# --------------------------------------------------
# 9. Save evaluation metrics
# --------------------------------------------------

metrics = {
    "dataset": "data/survey_clean.csv",
    "total_records": int(len(df)),
    "training_records": int(len(X_train)),
    "testing_records": int(len(X_test)),
    "features": FEATURES,
    "target": TARGET,
    "model": "Random Forest",
    "accuracy": float(accuracy),
    "classification_report": report,
    "confusion_matrix": cm.tolist(),
    "class_labels": class_labels.tolist(),
}

with open(MODEL_DIR / "metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)


# --------------------------------------------------
# 10. Save complete prediction pipeline
# --------------------------------------------------

joblib.dump(
    model,
    MODEL_DIR / "experience_model.pkl",
)

print("\nModel and evaluation files saved successfully!")
print("Location:", MODEL_DIR)
