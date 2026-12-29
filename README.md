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
- Comparison of Logistic Regression and Random Forest.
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
- SQL and SQLite
- Power BI
- Streamlit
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

Two classification algorithms were implemented and evaluated.

| **Metric** | **Logistic Regression** | **Random Forest** |
|---|---:|---:|
| Accuracy | 72.57% | 76.76% |
| Precision | 49.01% | 55.35% |
| Recall | 79.68% | 64.97% |
| F1 Score | 60.69% | 59.78% |
| ROC-AUC | 83.51% | 81.46% |

**Final Model: Logistic Regression**

It was selected because it achieved a higher recall of 79.68%, helping identify more customers who actually churned.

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
