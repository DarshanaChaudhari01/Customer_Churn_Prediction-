
# Customer Churn Prediction & Retention Analytics System

## 🚀 Live Application

[Open ChurnIQ – Customer Churn Prediction System](https://customer-churn-predicton-system.streamlit.app/)

---

An end-to-end Machine Learning project that analyzes customer behavior, predicts customer churn, and provides insights to improve customer retention.

## Project Overview

Customer Churn Prediction & Retention Analytics System helps identify customers who are likely to leave a service. It combines Machine Learning, data analysis, SQL, and Power BI to understand customer behavior and support better retention decisions.

**ChurnIQ** is the interactive Streamlit application developed for this project.

## Key Features

- Customer churn analysis and visualization.
- Customer churn prediction using Machine Learning.
- Implementation and comparison of Logistic Regression, Random Forest, and XGBoost.
- Model evaluation using Accuracy, Precision, Recall, F1 Score, and ROC-AUC.
- Customer retention recommendations.
- SQL-based customer data analysis.
- Interactive Power BI dashboard.
- Streamlit application with three sections:
  - Dashboard Overview
  - Churn Prediction
  - Retention Insights

## Technologies Used

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- XGBoost
- SQL and SQLite
- Power BI
- Streamlit
- Joblib
- Git and GitHub

## Dataset Information

**Dataset:** IBM Telco Customer Churn Dataset

- Original records: 7,043
- Cleaned records: 7,032
- Features: 21

After preprocessing, 11 records containing missing TotalCharges values were removed.

### Key Findings

| **Metric** | **Result** |
|---|---:|
| Total Customers | 7,032 |
| Churned Customers | 1,869 |
| Churn Rate | 26.58% |
| Non-Churn Rate | 73.42% |
| Month-to-Month Churn Rate | 42.71% |

## Machine Learning Performance

Three classification algorithms were implemented and evaluated:

1. Logistic Regression
2. Random Forest
3. XGBoost

### Model Comparison

| **Metric** | **Logistic Regression** | **Random Forest** | **XGBoost** |
|---|---:|---:|---:|
| Accuracy | 72.57% | 76.76% | **78.96%** |
| Precision | 49.01% | 55.35% | **62.42%** |
| Recall | **79.68%** | 64.97% | 52.41% |
| F1 Score | **60.69%** | 59.78% | 56.98% |
| ROC-AUC | 83.51% | 81.46% | **83.69%** |

### Final Selected Model: Logistic Regression

Logistic Regression was selected as the final prediction model because it achieved the highest Recall of **79.68%** among the three evaluated algorithms.

Higher recall helps identify a greater proportion of customers who actually churned, which is important for customer retention.

Although XGBoost achieved the highest Accuracy (78.96%) and ROC-AUC (83.69%), Logistic Regression was selected based on the project's recall-focused model selection approach.

### Model Evaluation Reports

The following evaluation reports are available in the `reports` folder:

- [Model Performance Comparison](./reports/model_comparison.csv)
- [XGBoost Confusion Matrix](./reports/xgboost_confusion_matrix.png)
- [XGBoost ROC Curve](./reports/xgboost_roc_curve.png)

## Power BI Dashboard

The interactive Power BI report contains three pages:

1. **Page One** – Customer churn overview and analysis.
2. **Page Two** – Customer segmentation and churn analysis.
3. **Retention Insight** – Customer retention KPIs and behavioral insights.

**Power BI Dashboard File:** [View / Download Customer_Churn_Dashboard.pbix](https://github.com/DarshanaChaudhari01/Customer_Churn_Prediction-/blob/main/powerbi/Customer_Churn_Dashboard.pbix)

### Dashboard Screenshots

#### 1. Page One

![Page One](./powerbi/Dashboard%20Images/page_one.png)

#### 2. Page Two

![Page Two](./powerbi/Dashboard%20Images/page_two.png)

#### 3. Retention Insight

![Retention Insight](./powerbi/Dashboard%20Images/retention_insight.png)

## ChurnIQ – Streamlit Application

The application allows users to:

- Explore customer churn statistics.
- Enter customer details.
- Predict churn probability.
- Identify high-risk and low-risk customers.
- View recommended retention actions.

## Project Structure

```text
Customer_Churn_Prediction/
│
├── app/
│   └── app.py
│
├── data/
│
├── models/
│   └── best_churn_model.pkl
│
├── powerbi/
│   └── Dashboard Images/
│
├── reports/
│   ├── model_comparison.csv
│   ├── xgboost_confusion_matrix.png
│   └── xgboost_roc_curve.png
│
├── sql/
│
├── src/
│   ├── create_database.py
│   ├── data_cleaning.py
│   ├── data_loading.py
│   ├── eda_analysis.py
│   ├── model_evaluation.py
│   ├── model_training.py
│   └── run_sql_analysis.py
│
├── requirements.txt
└── README.md
```

## Installation & Execution

### 1. Clone the repository

```bash
git clone https://github.com/DarshanaChaudhari01/Customer_Churn_Prediction-.git
```

### 2. Open project folder

```bash
cd Customer_Churn_Prediction-
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

### 4. Activate virtual environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app/app.py
```

## Author

**Darshana Vijay Chaudhari**

Final-Year B.Tech Data Science Student

**GitHub:** [DarshanaChaudhari01](https://github.com/DarshanaChaudhari01)

**Project Repository:** [Customer Churn Prediction & Retention Analytics](https://github.com/DarshanaChaudhari01/Customer_Churn_Prediction-)

---

## Copyright

Copyright (c) 2026 Darshana Vijay Chaudhari. All rights reserved.

Unauthorized copying, distribution, or use of this project without permission is prohibited.
