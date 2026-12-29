# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# 2. Separate features and target
X = df.drop(columns=["customerID", "Churn"])
y = df["Churn"].map({"No": 0, "Yes": 1})

# 3. Split dataset using the same random state
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Load saved best model
model = joblib.load("models/best_churn_model.pkl")

# 5. Make predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# 6. Calculate evaluation metrics
print("\nFINAL MODEL EVALUATION")
print("=" * 45)

print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(y_test, y_pred), 4))
print("Recall:", round(recall_score(y_test, y_pred), 4))
print("F1 Score:", round(f1_score(y_test, y_pred), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, y_prob), 4))

# 7. Classification report
print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test,
    y_pred,
    target_names=["No Churn", "Churn"]
))

# 8. Confusion matrix
print("\nCONFUSION MATRIX")
print(confusion_matrix(y_test, y_pred))

print("\nModel Evaluation Completed Successfully!")
