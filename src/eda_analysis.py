# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# Set chart style
sns.set_theme(style="whitegrid")

# 1. Churn Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.savefig("reports/churn_distribution.png")
plt.show()

# 2. Churn Percentage
churn_percentage = df["Churn"].value_counts(normalize=True) * 100

print("\nChurn Percentage:")
print(churn_percentage.round(2))

# 3. Churn by Contract
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.savefig("reports/churn_by_contract.png")
plt.show()

# 4. Monthly Charges vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.savefig("reports/monthly_charges_vs_churn.png")
plt.show()

# 5. Tenure vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="tenure")
plt.title("Customer Tenure vs Churn")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")
plt.savefig("reports/tenure_vs_churn.png")
plt.show()

print("\nEDA Analysis Completed Successfully!")
print("Charts saved in reports folder.")