
# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    RocCurveDisplay
)

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# 2. Separate features and target
X = df.drop(columns=["customerID", "Churn"])
y = df["Churn"].map({"No": 0, "Yes": 1})

# 3. Identify numerical and categorical columns
numerical_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "str"]
).columns.tolist()

# 4. Preprocessing
numerical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numerical_transformer, numerical_features),
    ("cat", categorical_transformer, categorical_features)
])

# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 6. Define three machine learning models
models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    ),

    "XGBoost": XGBClassifier(
        n_estimators=200,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    )
}

results = {}
trained_models = {}

# 7. Train and evaluate models
for name, model in models.items():

    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", model)
    ])

    print("\nTraining:", name)

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)
    probabilities = pipeline.predict_proba(X_test)[:, 1]

    results[name] = {
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, predictions, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_test, probabilities)
    }

    trained_models[name] = pipeline

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        target_names=["No Churn", "Churn"],
        zero_division=0
    ))

    # Save confusion matrix
    ConfusionMatrixDisplay.from_predictions(
        y_test,
        predictions,
        display_labels=["No Churn", "Churn"],
        cmap="Blues"
    )

    plt.title(f"{name} - Confusion Matrix")
    plt.tight_layout()

    filename = name.lower().replace(" ", "_")

    plt.savefig(
        f"reports/{filename}_confusion_matrix.png"
    )
    plt.close()

    # Save ROC curve
    RocCurveDisplay.from_predictions(
        y_test,
        probabilities
    )

    plt.title(f"{name} - ROC Curve")
    plt.tight_layout()

    plt.savefig(
        f"reports/{filename}_roc_curve.png"
    )
    plt.close()

# 8. Compare model performance
results_df = pd.DataFrame(results).T

print("\n" + "=" * 50)
print("MODEL COMPARISON")
print("=" * 50)

print(results_df.round(4))

# Save comparison results
results_df.to_csv("reports/model_comparison.csv")

# 9. Select model with highest recall
best_model_name = results_df["Recall"].idxmax()
best_model = trained_models[best_model_name]

# 10. Save best model
joblib.dump(
    best_model,
    "models/best_churn_model.pkl"
)

print("\nBest Model:", best_model_name)
print("Best Model Saved Successfully!")
print("\nModel Training Completed!")
