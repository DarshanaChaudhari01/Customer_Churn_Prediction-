# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

from pathlib import Path

import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ChurnIQ | Customer Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "best_churn_model.pkl"
DATA_PATH = BASE_DIR / "data" / "cleaned_customer_churn.csv"


# --------------------------------------------------
# 2. CUSTOM CSS - NAVY BLUE + WHITE THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #F3F6FA;
    color: #172B4D;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Hide default branding */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* General headings */

h1, h2, h3 {
    color: #17365D !important;
    font-weight: 700 !important;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(23, 54, 93, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
}

div[data-testid="stMetricValue"] {
    color: #17365D;
    font-weight: 700;
}

/* Inputs */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    border-radius: 9px;
}

/* Large prediction button */

.stFormSubmitButton > button {
    background: #17365D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 60px !important;
    font-size: 19px !important;
    font-weight: 800 !important;
    padding: 15px 30px !important;
    width: 100% !important;
    box-shadow: 0 4px 12px rgba(23, 54, 93, 0.18);
}

.stFormSubmitButton > button:hover {
    background: #24558A !important;
    color: #FFFFFF !important;
}

/* Other buttons */

.stButton > button {
    background: #17365D;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 24px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #24558A;
    color: white;
}

/* Information panels */

.info-panel {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 4px solid #2F75B5;
    padding: 18px;
    border-radius: 12px;
    margin: 10px 0;
    color: #172B4D;
}

/* Header */

.hero {
    background: linear-gradient(120deg, #14243D, #244D75);
    padding: 25px 32px;
    border-radius: 16px;
    color: white;
    margin-bottom: 22px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 30px !important;
    font-weight: 700 !important;
    margin-bottom: 8px;
}

.hero p {
    color: #D5E3F1 !important;
    font-size: 14px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #DCE3EB;
}

[data-testid="stSidebar"] h2 {
    color: #17365D !important;
    font-weight: 700 !important;
}

/* Navigation alignment */

[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 10px !important;
    width: 100% !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label {
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    min-height: 58px !important;
    padding: 12px 14px !important;
    margin: 0 !important;
    border-radius: 10px !important;
    background: #F3F6FA !important;
    color: #17365D !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    line-height: 1.4 !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label p {
    font-size: 16px !important;
    font-weight: 600 !important;
    color: #17365D !important;
    margin: 0 !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
    background: #E4ECF5 !important;
    border-left: 4px solid #17365D !important;
}

/* Prediction result cards */

.risk-high {
    background: #FFF1F0;
    border: 1px solid #FECACA;
    border-left: 5px solid #DC3545;
    padding: 22px;
    border-radius: 12px;
}

.risk-low {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    border-left: 5px solid #16A34A;
    padding: 22px;
    border-radius: 12px;
}

/* Dividers */

hr {
    border-color: #DCE3EB;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. LOAD MODEL AND DATA
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    return None


try:
    model = load_model()
except Exception as e:
    st.error(f"Unable to load ML model: {e}")
    st.stop()

df = load_data()


# --------------------------------------------------
# 4. APPLICATION HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>ChurnIQ</h1>
        <p>Customer Intelligence & Retention Analytics Platform</p>
        <p>
            Understand customer behaviour. Predict churn risk.
            Make smarter retention decisions.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# 5. LEFT-SIDE NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.markdown("## ChurnIQ")

    st.caption("Customer Intelligence Platform")

    st.divider()

    st.markdown("### NAVIGATION")

    selected_page = st.radio(
        "Select Page",
        [
            "📊  Dashboard Overview",
            "🤖  Churn Prediction",
            "💡  Retention Insights"
        ],
        label_visibility="collapsed"
    )


# ==================================================
# 6. DASHBOARD OVERVIEW
# ==================================================

if selected_page == "📊  Dashboard Overview":

    st.header("Business Overview")

    st.caption(
        "A snapshot of customer churn and business performance."
    )

    if df is not None:

        total_customers = len(df)

        churned_customers = (
            df["Churn"] == "Yes"
        ).sum()

        retained_customers = (
            df["Churn"] == "No"
        ).sum()

        churn_rate = (
            churned_customers / total_customers
        ) * 100

        avg_monthly = df["MonthlyCharges"].mean()

        # KPI CARDS

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Customers",
            f"{total_customers:,}"
        )

        c2.metric(
            "Churned Customers",
            f"{churned_customers:,}"
        )

        c3.metric(
            "Churn Rate",
            f"{churn_rate:.2f}%"
        )

        c4.metric(
            "Avg. Monthly Charges",
            f"${avg_monthly:.2f}"
        )

        st.divider()

        # CHARTS

        left, right = st.columns(2)

        with left:

            st.subheader("Customer Churn Distribution")

            churn_counts = df["Churn"].value_counts()

            st.bar_chart(
                churn_counts,
                color="#2F75B5"
            )

        with right:

            st.subheader("Churn by Contract Type")

            contract_data = pd.crosstab(
                df["Contract"],
                df["Churn"]
            )

            if "Yes" in contract_data.columns:

                st.bar_chart(
                    contract_data[["Yes"]],
                    color="#2F75B5"
                )

        st.divider()

        # CUSTOMER SUMMARY

        st.subheader("Customer Summary")

        summary = pd.DataFrame({
            "Customer Category": [
                "Retained Customers",
                "Churned Customers"
            ],
            "Customers": [
                retained_customers,
                churned_customers
            ]
        })

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "Dataset not found. Please check the data folder."
        )


# ==================================================
# 7. CHURN PREDICTION
# ==================================================

elif selected_page == "🤖  Churn Prediction":

    st.header("AI-Powered Churn Prediction")

    st.caption(
        "Enter customer information to estimate the probability "
        "of customer churn."
    )

    with st.form("customer_prediction_form"):

        # CUSTOMER PROFILE

        st.subheader("01. Customer Profile")

        col1, col2, col3 = st.columns(3)

        with col1:

            gender = st.selectbox(
                "Gender",
                ["Male", "Female"]
            )

            senior_citizen = st.selectbox(
                "Senior Citizen",
                [0, 1]
            )

            partner = st.selectbox(
                "Partner",
                ["Yes", "No"]
            )

        with col2:

            dependents = st.selectbox(
                "Dependents",
                ["Yes", "No"]
            )

            tenure = st.slider(
                "Tenure (Months)",
                0, 72, 12
            )

            phone_service = st.selectbox(
                "Phone Service",
                ["Yes", "No"]
            )

        with col3:

            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["Yes", "No", "No phone service"]
            )

            paperless_billing = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

        st.divider()

        # INTERNET SERVICES

        st.subheader("02. Internet & Services")

        col4, col5, col6 = st.columns(3)

        with col4:

            internet_service = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

            online_security = st.selectbox(
                "Online Security",
                ["Yes", "No", "No internet service"]
            )

            online_backup = st.selectbox(
                "Online Backup",
                ["Yes", "No", "No internet service"]
            )

        with col5:

            device_protection = st.selectbox(
                "Device Protection",
                ["Yes", "No", "No internet service"]
            )

            tech_support = st.selectbox(
                "Tech Support",
                ["Yes", "No", "No internet service"]
            )

        with col6:

            streaming_tv = st.selectbox(
                "Streaming TV",
                ["Yes", "No", "No internet service"]
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["Yes", "No", "No internet service"]
            )

        st.divider()

        # BILLING DETAILS

        st.subheader("03. Billing & Contract")

        col7, col8, col9 = st.columns(3)

        with col7:

            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

        with col8:

            payment_method = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )

        with col9:

            monthly_charges = st.number_input(
                "Monthly Charges ($)",
                min_value=0.0,
                max_value=200.0,
                value=70.0
            )

            total_charges = st.number_input(
                "Total Charges ($)",
                min_value=0.0,
                value=840.0
            )

        st.divider()

        # LARGE PREDICTION BUTTON

        predict_button = st.form_submit_button(
            "PREDICT CUSTOMER CHURN  →",
            type="primary",
            use_container_width=True
        )

    # PREDICTION RESULTS

    if predict_button:

        customer_data = pd.DataFrame([{
            "gender": gender,
            "SeniorCitizen": senior_citizen,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone_service,
            "MultipleLines": multiple_lines,
            "InternetService": internet_service,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless_billing,
            "PaymentMethod": payment_method,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges
        }])

        try:

            prediction = model.predict(customer_data)[0]

            probability = model.predict_proba(
                customer_data
            )[0][1]

            st.divider()

            st.subheader("Prediction Results")

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )

                st.progress(float(probability))

            with result_col2:

                if prediction == 1:

                    st.markdown("""
                    <div class="risk-high">
                        <h3 style="color:#B91C1C !important;">
                            High Churn Risk
                        </h3>
                        <p>
                            The model predicts that this customer
                            may leave the service.
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                else:

                    st.markdown("""
                    <div class="risk-low">
                        <h3 style="color:#047857 !important;">
                            Low Churn Risk
                        </h3>
                        <p>
                            The model predicts that this customer
                            is likely to stay.
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

            st.divider()

            st.subheader("Recommended Actions")

            if prediction == 1:

                suggestions = []

                if contract == "Month-to-month":

                    suggestions.append(
                        "Offer a long-term contract discount."
                    )

                if monthly_charges > 70:

                    suggestions.append(
                        "Review pricing and provide suitable offers."
                    )

                if tech_support == "No":

                    suggestions.append(
                        "Offer technical support services."
                    )

                if tenure < 12:

                    suggestions.append(
                        "Provide onboarding and loyalty benefits."
                    )

                suggestions.append(
                    "Contact the customer and understand their concerns."
                )

                for suggestion in suggestions:

                    st.markdown(
                        f'<div class="info-panel">✓ {suggestion}</div>',
                        unsafe_allow_html=True
                    )

            else:

                st.markdown("""
                <div class="info-panel">
                    ✓ Continue providing quality services.
                </div>

                <div class="info-panel">
                    ✓ Monitor customer satisfaction.
                </div>

                <div class="info-panel">
                    ✓ Maintain regular customer engagement.
                </div>
                """, unsafe_allow_html=True)

            st.caption(
                "Prediction generated using the trained Logistic "
                "Regression model. Results are estimates, not guarantees."
            )

        except Exception as e:

            st.error(f"Prediction error: {e}")


# ==================================================
# 8. RETENTION INSIGHTS
# ==================================================

elif selected_page == "💡  Retention Insights":

    st.header("Customer Retention Insights")

    st.caption(
        "Explore customer behaviour and identify areas "
        "that may require retention strategies."
    )

    if df is not None:

        churned_df = df[df["Churn"] == "Yes"]

        # RETENTION KPI CARDS

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Churned Customers",
            f"{len(churned_df):,}"
        )

        c2.metric(
            "Avg. Tenure of Churned",
            f"{churned_df['tenure'].mean():.1f} months"
        )

        c3.metric(
            "Avg. Monthly Charges",
            f"${churned_df['MonthlyCharges'].mean():.2f}"
        )

        st.divider()

        # RETENTION CHARTS

        left, right = st.columns(2)

        with left:

            st.subheader("Churn Rate by Contract")

            contract_rate = (
                df.groupby("Contract")["Churn"]
                .apply(lambda x: (x == "Yes").mean() * 100)
                .sort_values(ascending=False)
            )

            st.bar_chart(
                contract_rate,
                color="#2F75B5"
            )

        with right:

            st.subheader("Churn by Payment Method")

            payment_data = pd.crosstab(
                df["PaymentMethod"],
                df["Churn"]
            )

            if "Yes" in payment_data.columns:

                st.bar_chart(
                    payment_data[["Yes"]],
                    color="#2F75B5"
                )

        st.divider()

        # RETENTION OPPORTUNITIES

        st.subheader("Retention Opportunities")

        st.markdown("""
        <div class="info-panel">
            <b>01. Contract Improvement</b><br>
            Encourage month-to-month customers to explore
            longer-term contract options.
        </div>

        <div class="info-panel">
            <b>02. Pricing Strategy</b><br>
            Review pricing and suitable offers for customers
            with higher monthly charges.
        </div>

        <div class="info-panel">
            <b>03. Customer Engagement</b><br>
            Provide onboarding assistance and proactive
            customer support.
        </div>

        <div class="info-panel">
            <b>04. Payment Experience</b><br>
            Review payment methods and identify opportunities
            to improve the billing experience.
        </div>
        """, unsafe_allow_html=True)

    else:

        st.warning(
            "Dataset not found. Please check the data folder."
        )


# --------------------------------------------------
# 9. FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:12px;">
    <p style="color:#64748B; font-size:13px;">
        ChurnIQ | Customer Churn Prediction & Retention Analytics
    </p>
    <p style="color:#94A3B8; font-size:11px;">
        Powered by Python, Machine Learning and Streamlit
    </p>
</div>
""", unsafe_allow_html=True)
