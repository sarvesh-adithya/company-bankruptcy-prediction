# 📉 Company Bankruptcy Prediction System

A Machine Learning-based web application that predicts whether a company is at risk of bankruptcy using financial indicators. The project combines predictive analytics, explainable AI (SHAP), and an interactive Streamlit dashboard to support financial risk assessment and decision-making.

---

## 🚀 Live Demo

🌐 Streamlit App:

https://sarvesh-adithya-company-bankruptcy-prediction-app-djha3q.streamlit.app

📂 GitHub Repository:

https://github.com/sarvesh-adithya/company-bankruptcy-prediction

---

## 📖 Project Overview

Bankruptcy prediction is a critical task for investors, banks, lenders, and financial institutions. Early detection of financially distressed companies can help reduce investment risk and improve strategic decision-making.

This project develops a Machine Learning model capable of predicting whether a company is likely to become bankrupt based on financial indicators. The project also incorporates Explainable AI (SHAP) to understand the key factors influencing predictions.

---

## 🎯 Objectives

- Predict company bankruptcy using financial indicators.
- Compare multiple Machine Learning classification models.
- Select the most effective model based on business requirements.
- Interpret predictions using SHAP Explainable AI.
- Deploy the model as a user-friendly web application using Streamlit.

---

## 📊 Dataset

**Dataset:** Company Bankruptcy Prediction Dataset

The dataset contains financial and accounting indicators collected from companies and is used to predict bankruptcy risk.

### Target Variable

| Value | Meaning |
|---------|---------|
| 0 | Healthy Company |
| 1 | Bankrupt Company |

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- SHAP
- Matplotlib
- Streamlit
- Joblib
- Jupyter Notebook

---

## 🔬 Machine Learning Workflow

### 1. Data Preprocessing
- Data Cleaning
- Feature Selection
- Train-Test Split
- Class Imbalance Handling

### 2. Model Training

The following models were trained and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- XGBoost
- Voting Classifier (Ensemble Learning)

### 3. Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

---

## 🏆 Final Model Selection

### Logistic Regression

After evaluating all candidate models, Logistic Regression was selected as the final model because it achieved the strongest performance in identifying bankrupt companies.

### Final Performance

| Metric | Score |
|----------|----------|
| Recall | 86.36% |
| ROC-AUC | 93.45% |

### Why Logistic Regression?

Although ensemble models were tested, Logistic Regression provided:

- Highest Recall
- Highest ROC-AUC
- Better detection of bankruptcy cases
- Better suitability for financial risk prediction

Since missing a bankrupt company is more costly than a false alarm, Recall was prioritized during model selection.

---

## 🔍 Explainable AI (SHAP)

SHAP (SHapley Additive Explanations) was used to identify the most influential financial indicators affecting bankruptcy predictions.

### Top Influential Features

1. Borrowing Dependency
2. Persistent EPS in the Last Four Seasons
3. ROA(C) before Interest and Depreciation before Interest
4. Retained Earnings to Total Assets
5. Net Income to Total Assets
6. Current Liability to Current Assets
7. ROA(B) before Interest and Depreciation after Tax
8. Current Liabilities / Equity
9. ROA(A) before Interest and % after Tax
10. Net Income to Stockholder's Equity

These features contributed most significantly to the model's decision-making process.

---

## 🌐 Streamlit Web Application

The deployed application allows users to:

✅ Enter financial indicators

✅ Predict bankruptcy risk in real-time

✅ View bankruptcy probability

✅ Assess company risk levels

✅ Explore SHAP-based feature importance

### Application Features

- Interactive Dashboard
- Financial Risk Assessment
- Bankruptcy Probability Score
- Model Performance Metrics
- SHAP Explainability Section

---

## 📂 Project Structure

```text
company-bankruptcy-prediction/
│
├── app.py
├── final_bankruptcy_model.pkl
├── requirements.txt
├── bankruptcy_prediction.ipynb
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/sarvesh-adithya/company-bankruptcy-prediction.git
```

### Navigate to Project Directory

```bash
cd company-bankruptcy-prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📈 Business Impact

The proposed bankruptcy prediction system can help:

- Investors evaluate financial risk before investing.
- Banks improve loan approval decisions.
- Financial institutions reduce exposure to high-risk companies.
- Businesses identify financial distress at an early stage.

Early detection enables proactive decision-making and better financial risk management.

---


## 👨‍💻 Author

### Sarvesh Adithya

Aspiring Data Scientist | Machine Learning Enthusiast

GitHub:

https://github.com/sarvesh-adithya

---

## ⭐ Support

If you found this project useful, please consider giving the repository a star ⭐ and sharing it with others.

---

## 📜 License

This project is intended for educational and portfolio purposes.
