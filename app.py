import streamlit as st
import pandas as pd
import joblib

# =========================
# LOAD MODEL
# =========================
model = joblib.load("final_bankruptcy_model.pkl")

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Company Bankruptcy Prediction",
    page_icon="📉",
    layout="wide"
)

# =========================
# HEADER
# =========================
st.title("📉 Company Bankruptcy Prediction System")

st.markdown("""
Predict whether a company is at risk of bankruptcy using financial indicators
and a Machine Learning model.
""")

# =========================
# MODEL INFO
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Final Model", "Logistic Regression")

with col2:
    st.metric("Recall", "86.36%")

with col3:
    st.metric("ROC-AUC", "93.45%")

st.markdown("---")

# =========================
# ABOUT SECTION
# =========================
with st.expander("ℹ️ About This Project"):
    st.write("""
    This project predicts company bankruptcy using financial indicators.

    - Dataset: Company Bankruptcy Prediction Dataset
    - Features Used: 25 selected financial indicators
    - Final Model: Logistic Regression
    - Goal: Early identification of financially distressed companies
    """)

with st.expander("🔝 Top Influential Features (SHAP Analysis)"):
    st.write("""
    The following financial indicators had the greatest impact on bankruptcy predictions:

    1. Borrowing dependency
    2. Persistent EPS in the Last Four Seasons
    3. ROA(C) before interest and depreciation before interest
    4. Retained Earnings to Total Assets
    5. Net Income to Total Assets
    6. Current Liability to Current Assets
    7. ROA(B) before interest and depreciation after tax
    8. Current Liabilities/Equity
    9. ROA(A) before interest and % after tax
    10. Net Income to Stockholder's Equity
    """)

# =========================
# SAMPLE DATA
# =========================
sample_data = {
    'ROA(C) before interest and depreciation before interest': 0.12,
    'ROA(A) before interest and % after tax': 0.11,
    'ROA(B) before interest and depreciation after tax': 0.10,
    'Net Value Per Share (B)': 0.20,
    'Net Value Per Share (A)': 0.20,
    'Net Value Per Share (C)': 0.20,
    'Persistent EPS in the Last Four Seasons': 0.15,
    'Operating Profit Per Share (Yuan ¥)': 0.12,
    'Per Share Net profit before tax (Yuan ¥)': 0.10,
    'Debt ratio %': 0.40,
    'Net worth/Assets': 0.55,
    'Borrowing dependency': 0.30,
    'Operating profit/Paid-in capital': 0.08,
    'Net profit before tax/Paid-in capital': 0.07,
    'Working Capital to Total Assets': 0.18,
    'Current Liability to Assets': 0.22,
    'Working Capital/Equity': 0.28,
    'Current Liabilities/Equity': 0.35,
    'Retained Earnings to Total Assets': 0.21,
    'Current Liability to Equity': 0.30,
    'Current Liability to Current Assets': 0.25,
    'Liability-Assets Flag': 0,
    'Net Income to Total Assets': 0.09,
    "Net Income to Stockholder's Equity": 0.11,
    'Liability to Equity': 0.45
}

use_sample = st.button("📋 Load Sample Data")

# =========================
# INPUT SECTIONS
# =========================

st.subheader("📊 Financial Indicators")

col1, col2 = st.columns(2)

inputs = {}

with col1:

    st.markdown("### 📈 Profitability Metrics")

    inputs['ROA(C) before interest and depreciation before interest'] = st.number_input(
        'ROA(C) before interest and depreciation before interest',
        value=sample_data['ROA(C) before interest and depreciation before interest'] if use_sample else 0.1
    )

    inputs['ROA(A) before interest and % after tax'] = st.number_input(
        'ROA(A) before interest and % after tax',
        value=sample_data['ROA(A) before interest and % after tax'] if use_sample else 0.1
    )

    inputs['ROA(B) before interest and depreciation after tax'] = st.number_input(
        'ROA(B) before interest and depreciation after tax',
        value=sample_data['ROA(B) before interest and depreciation after tax'] if use_sample else 0.1
    )

    inputs['Persistent EPS in the Last Four Seasons'] = st.number_input(
        'Persistent EPS in the Last Four Seasons',
        value=sample_data['Persistent EPS in the Last Four Seasons'] if use_sample else 0.1
    )

    inputs['Operating Profit Per Share (Yuan ¥)'] = st.number_input(
        'Operating Profit Per Share (Yuan ¥)',
        value=sample_data['Operating Profit Per Share (Yuan ¥)'] if use_sample else 0.1
    )

    inputs['Per Share Net profit before tax (Yuan ¥)'] = st.number_input(
        'Per Share Net profit before tax (Yuan ¥)',
        value=sample_data['Per Share Net profit before tax (Yuan ¥)'] if use_sample else 0.1
    )

    st.markdown("### 💰 Share Value Metrics")

    inputs['Net Value Per Share (A)'] = st.number_input(
        'Net Value Per Share (A)',
        value=sample_data['Net Value Per Share (A)'] if use_sample else 0.1
    )

    inputs['Net Value Per Share (B)'] = st.number_input(
        'Net Value Per Share (B)',
        value=sample_data['Net Value Per Share (B)'] if use_sample else 0.1
    )

    inputs['Net Value Per Share (C)'] = st.number_input(
        'Net Value Per Share (C)',
        value=sample_data['Net Value Per Share (C)'] if use_sample else 0.1
    )

with col2:

    st.markdown("### 🏦 Debt & Liability Metrics")

    remaining_features = [
        'Debt ratio %',
        'Net worth/Assets',
        'Borrowing dependency',
        'Operating profit/Paid-in capital',
        'Net profit before tax/Paid-in capital',
        'Working Capital to Total Assets',
        'Current Liability to Assets',
        'Working Capital/Equity',
        'Current Liabilities/Equity',
        'Retained Earnings to Total Assets',
        'Current Liability to Equity',
        'Current Liability to Current Assets',
        'Liability-Assets Flag',
        'Net Income to Total Assets',
        "Net Income to Stockholder's Equity",
        'Liability to Equity'
    ]

    for feature in remaining_features:
        inputs[feature] = st.number_input(
            feature,
            value=sample_data[feature] if use_sample else 0.1
        )

# =========================
# PREDICTION
# =========================

st.markdown("---")

if st.button("🔍 Predict Bankruptcy Risk"):

    input_df = pd.DataFrame([inputs])

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    st.subheader("Prediction Result")

    st.progress(float(probability))

    if prediction == 1:
        st.error(
            f"⚠️ High Bankruptcy Risk\n\nProbability: {probability:.2%}"
        )
    else:
        st.success(
            f"✅ Low Bankruptcy Risk\n\nProbability: {probability:.2%}"
        )

    st.metric(
        "Bankruptcy Probability",
        f"{probability:.2%}"
    )

    st.subheader("Risk Assessment")

    if probability >= 0.75:
        st.error("🔴 Very High Risk")
    elif probability >= 0.50:
        st.warning("🟠 Moderate Risk")
    elif probability >= 0.25:
        st.info("🟡 Low Risk")
    else:
        st.success("🟢 Very Low Risk")

    with st.expander("📄 View Input Data"):
        st.dataframe(input_df)

# =========================
# FOOTER
# =========================

st.markdown("---")
st.markdown(
    "Developed by **Sarvesh Adithya** | Bankruptcy Prediction using Machine Learning"
)