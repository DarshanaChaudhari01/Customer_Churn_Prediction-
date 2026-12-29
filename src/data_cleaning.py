# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import pandas as pd

# Load dataset
file_path = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(file_path)

# Convert TotalCharges into numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Check missing values after conversion
print("Missing Values After Conversion:")
print(df.isnull().sum())

# Remove rows with missing TotalCharges
df.dropna(subset=["TotalCharges"], inplace=True)

# Check final dataset
print("\nFinal Dataset Shape:")
print(df.shape)

print("\nFinal Data Types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("data/cleaned_customer_churn.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")